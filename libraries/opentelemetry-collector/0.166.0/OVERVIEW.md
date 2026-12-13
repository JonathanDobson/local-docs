# OpenTelemetry Collector v0.166.0 (core + contrib)

The OpenTelemetry Collector is a vendor-neutral agent/gateway that receives, processes and
exports telemetry (traces, metrics, logs, profiles). This set is release **v0.166.0**, with the
Collector's stable Go modules at v1.72.0. It covers both the core repository
(`opentelemetry-collector`) and the contrib repository (`opentelemetry-collector-contrib`,
release v1.5.0/v0.166.0) at their `v0.166.0` tags. It also includes the Collector and
Kubernetes pages of opentelemetry.io, as the site's own rendered Markdown (an unversioned
snapshot from 2026-12-04).

AWS's distribution of the Collector (ADOT) is a separate set, `adot/0.51.0`. It is built on
upstream v0.158.0.

## Layout

| Folder | What it holds |
|---|---|
| `content/website/collector/` | opentelemetry.io Collector guide: quick start, install (Docker, Kubernetes, Linux/macOS/Windows binaries), `configuration.md`, deployment patterns (`deploy/agent.md`, `deploy/gateway.md`), scaling, resiliency, performance, internal telemetry, troubleshooting, distributions, custom builds with OCB (`extend/ocb.md`), writing custom components, and component tables (`components/*.md`, HTML tables). |
| `content/website/platforms/kubernetes/` | Kubernetes: Helm charts, the OpenTelemetry Operator (auto-instrumentation, Target Allocator, HPA), and Collector components for Kubernetes. |
| `content/core/` | Core repo. `receiver/otlpreceiver/`, `exporter/otlpexporter/` (`otlp_grpc`), `exporter/otlphttpexporter/` (`otlp_http`), `exporter/debugexporter/`, `processor/batchprocessor/`, `processor/memorylimiterprocessor/`, `extension/zpagesextension/`, `connector/forwardconnector/`. `cmd/builder/` is OCB. `docs/` covers component stability, security best practices, internal architecture and RFCs. Changelogs: `CHANGELOG.md` (user-facing) and `CHANGELOG-API.md` (Go API). |
| `content/contrib/` | Contrib repo. `receiver/`, `processor/`, `exporter/`, `extension/` and `connector/` have one folder per component. Each folder has a `README.md` (config options and examples) and, often, a generated `documentation.md` listing the metrics, attributes and resource attributes it emits. `pkg/ottl/` is the OpenTelemetry Transformation Language (OTTL), with its functions in `pkg/ottl/ottlfuncs/README.md`. `examples/` holds sample deployments. `CHANGELOG.md` is the contrib changelog. |

## Where to look for…

- **Config file structure** (`receivers`, `processors`, `exporters`, `connectors`, `extensions`, `service.pipelines`), env-var substitution `${env:VAR}`, TLS/mTLS, auth, proxies → `content/website/collector/configuration.md`
- **Install / run in Docker or Kubernetes** → `content/website/collector/install/`, `content/website/platforms/kubernetes/helm/collector.md`
- **Agent vs gateway deployment** → `content/website/collector/deploy/agent.md`, `gateway.md`, `deploy/other/agent-to-gateway.md`
- **Which distribution has which component** (`otelcol`, `otelcol-contrib`, `otelcol-k8s`, `otelcol-otlp`) → `content/website/collector/distributions.md`, `content/website/collector/components/*.md`
- **One component's settings** → `content/contrib/<kind>/<name><kind>/README.md` (e.g. `processor/k8sattributesprocessor/`), or `content/core/<kind>/...` for OTLP, debug, batch and memory_limiter
- **Transforming or filtering data** (OTTL) → `content/website/collector/transforming-telemetry.md`, `content/contrib/processor/transformprocessor/README.md`, `filterprocessor/README.md`, `content/contrib/pkg/ottl/`
- **Sampling** → `content/contrib/processor/tailsamplingprocessor/README.md`, `probabilisticsamplerprocessor/README.md`, plus `exporter/loadbalancingexporter/` for scaling tail sampling
- **Kubernetes metadata** → `content/contrib/processor/k8sattributesprocessor/README.md`, `content/website/platforms/kubernetes/collector/components.md`
- **AWS backends** → `content/contrib/exporter/awsxrayexporter/`, `awsemfexporter/`, `awscloudwatchlogsexporter/`, `prometheusremotewriteexporter/` (AMP) with `extension/sigv4authextension/`, and `processor/resourcedetectionprocessor/` (EC2/ECS/EKS detectors)
- **Batching, retries and queues** (`sending_queue`, `retry_on_failure`) → `content/core/exporter/exporterhelper/README.md`, `content/website/collector/resiliency.md`
- **Monitoring the Collector itself** → `content/website/collector/internal-telemetry.md`, `content/core/docs/observability.md`
- **Troubleshooting** (debug exporter, zPages, pprof, `--feature-gates=otelcol.printInitialConfig`) → `content/website/collector/troubleshooting.md`, `configuration.md` ("How to examine the final configuration")
- **Building a custom Collector** → `content/website/collector/extend/ocb.md`, `content/core/cmd/builder/README.md`
- **Security hardening** → `content/core/docs/security-best-practices.md`
- **What changed / breaking changes** → `content/core/CHANGELOG.md`, `content/contrib/CHANGELOG.md` (look for 🛑 Breaking changes 🛑)

## Version notes

- Each release carries two numbers: v1.x for the Go modules that have reached stable and v0.x for the rest. Images, binaries and the contrib release use the v0.x number (`0.166.0`).
- **OTLP exporter renames (core v0.144.0):** `otlp` → **`otlp_grpc`** and `otlphttp` → **`otlp_http`**. The old names still work as deprecated aliases. Current docs and READMEs use the new names. The folders are still `otlpexporter/` and `otlphttpexporter/`.
- v0.166.0 adds feature gates `receiver.otlp.sanitizeInvalidUTF8` and `receiver.otlp.rejectInvalidUTF8`, and a gRPC client option `pick_first.shuffle_address_list`. It also hardens the OTLP exporters and `confighttp` against oversized responses (see `content/core/CHANGELOG.md`, section `v1.72.0/v0.166.0`).
- The batch processor's stability is beta. Exporter-level batching through `sending_queue` is documented in `exporterhelper`.

## Search tips

- Config uses the component **type** (`otlp_grpc`, `k8sattributes`, `tail_sampling`), but folders use the Go package name (`k8sattributesprocessor`). A name after a slash is an instance ID: `otlp_grpc/jaeger` is a second `otlp_grpc` exporter called `jaeger`.
- "Pipelines" live under `service.pipelines.<signal>[/name]`. "Connectors" join two pipelines (for example `spanmetrics` turns spans into metrics).
- Stability levels (development, alpha, beta, stable, deprecated, unmaintained) appear in the table at the top of each component README. They are defined in `content/core/docs/component-stability.md`.
- Generated `documentation.md` files list the metric names (for example `system.cpu.time`) that scraping receivers emit.
- OCB stands for OpenTelemetry Collector Builder (`builder`). OTTL stands for OpenTelemetry Transformation Language. OpAMP stands for Open Agent Management Protocol (see `content/website/collector/management.md`).
