# AWS Distro for OpenTelemetry (ADOT) — Collector v0.51.0

ADOT is AWS's supported distribution of OpenTelemetry. It has two parts. The **ADOT
Collector** is a build of the upstream OpenTelemetry Collector with a chosen set of
components, including AWS-specific ones (X-Ray, CloudWatch EMF, ECS/EKS container metrics,
SigV4 auth). The **ADOT SDKs/agents** are per-language auto-instrumentation distros
preconfigured for AWS. This set covers:

- **ADOT Collector v0.51.0** (released 2026-10-28) at its git tag: README, sample configs and
  release notes. Its `go.mod` pins **upstream Collector/contrib v0.158.0**.
- **The upstream component READMEs at v0.158.0** for exactly the components ADOT bundles,
  so the config options match what ADOT runs.
- **The aws-otel.github.io docs site** (main branch, unversioned, 2026-12-04).
- **ADOT JavaScript** (`@aws/aws-distro-opentelemetry-node-autoinstrumentation`) **0.15.0**.

The plain upstream Collector at v0.166.0 is the separate `opentelemetry-collector` set. The
upstream JS SDK is `opentelemetry-js`.

## Read this first: AWS's current recommendation

The ADOT docs now steer users away from the ADOT Collector for CloudWatch
(`content/website/docs/introduction.mdx`). To send OpenTelemetry data to Amazon CloudWatch, AWS
now recommends the **CloudWatch agent** or **any OpenTelemetry Collector exporting to the
CloudWatch OTLP endpoints**. You can also export traces and logs directly from the ADOT SDKs
("collector-less"). The ADOT SDKs and auto-instrumentation remain supported, and they power
**CloudWatch Application Signals**. 66 of the site's 111 doc pages open with "This page is
deprecated" and point to upstream or docs.aws.amazon.com pages, which are not in this set.
Release announcements have moved to GitHub
(`content/release-notes/blog/aws-distro-for-opentelemetry-releases-no-longer-announced.mdx`).

## Layout

| Folder | What it holds |
|---|---|
| `content/collector/` | aws-otel-collector at v0.51.0. `README.md` has the **built-in component table**. `config/` holds ready-made configs for ECS, EKS Prometheus and App Runner (`config/ecs/ecs-default-config.yaml` and others). `examples/` and `deployment-template/` hold Docker Compose, ECS task definitions, EKS manifests and CloudFormation templates. `docs/developers/` covers building, running on Docker/EKS and Container Insights recipes. |
| `content/upstream-components/` | README and `documentation.md` at upstream v0.158.0 for each component in the ADOT README table, laid out as `opentelemetry-collector{,-contrib}/<kind>/<component>/`. |
| `content/website/docs/` | aws-otel.github.io. `getting-started/` covers the collector, EKS add-on, ECS, Lambda, X-Ray, CloudWatch metrics, Container Insights, Prometheus remote write, sampling, and a page per language SDK (`javascript-sdk.mdx`, `js-sdk/`). `setup/` covers EC2, ECS, on-premises, IAM permissions and Docker images. `components/` gives notes on specific receivers, exporters, processors and confmap providers. |
| `content/website/blogs/` | Migration and notice posts (move to OTLP, SigV4, migrating to ADOT). |
| `content/js-instrumentation/` | ADOT JS distro v0.15.0: `README.md` (GenAI instrumentations, configuration), `CHANGELOG.md`, the `aws-distro-opentelemetry-node-autoinstrumentation/` package README, and the CloudWatch plugin. |
| `content/release-notes/` | `collector/v*.md` holds the ADOT Collector release notes. `blog/` holds older release posts for the Collector, Lambda layers and language agents. |

## Where to look for…

- **Which components ADOT includes** → `content/collector/README.md` (component table), then `content/upstream-components/...` for each one's settings
- **Running the ADOT Collector on ECS** (sidecar, `--config=/etc/ecs/ecs-default-config.yaml`, config from SSM via `AOT_CONFIG_CONTENT`) → `content/website/docs/setup/ecs.mdx`, `setup/ecs/config-through-ssm.mdx`, `content/collector/config/ecs/`
- **EKS add-on** (install, configure, Operator auto-instrumentation, Target Allocator) → `content/website/docs/getting-started/adot-eks-add-on/`
- **Lambda layers** (supported runtimes, per-region layer ARNs, custom collector config) → `content/website/docs/getting-started/lambda.mdx`, `getting-started/lambda/lambda-js.mdx`, `lambda/lambda-custom-configuration.mdx`
- **Node.js with ADOT** (`NODE_OPTIONS="--require @aws/aws-distro-opentelemetry-node-autoinstrumentation/register"`) → `content/website/docs/getting-started/js-sdk/trace-metric-auto-instr.mdx`, `content/js-instrumentation/README.md`
- **X-Ray** (awsxray exporter/receiver, X-Ray propagator, ID generator, sampling) → `content/website/docs/getting-started/x-ray.mdx`, `remote-sampling.mdx`, `content/upstream-components/opentelemetry-collector-contrib/exporter/awsxrayexporter/`
- **CloudWatch metrics via EMF** → `content/website/docs/getting-started/cloudwatch-metrics.mdx`, `content/upstream-components/opentelemetry-collector-contrib/exporter/awsemfexporter/`
- **Amazon Managed Service for Prometheus** (prometheusremotewrite + sigv4auth) → `content/website/docs/getting-started/prometheus-remote-write-exporter.mdx` (deprecated; points at the AMP user guide), `content/upstream-components/.../extension/sigv4authextension/`
- **Container Insights** → `content/website/docs/getting-started/container-insights/`, `content/collector/docs/developers/container-insights-*.md`
- **IAM permissions** → `content/website/docs/setup/permissions.mdx`, `setup/ecs/create-iam-policy.mdx`
- **What changed in a Collector release** → `content/release-notes/collector/v0.51.0.md` (and earlier)

## Version notes

- ADOT Collector v0.51.0 tracks upstream **v0.158.0**, eight releases behind upstream's v0.166.0 at the time of ingest. Upstream renamed the OTLP exporters to `otlp_grpc` / `otlp_http` in v0.144.0, so check the v0.158.0 READMEs in `content/upstream-components/` for the names and options ADOT accepts.
- The README warns of a **planned removal of the `datadog`, `logzio`, `sapm` and `signalfx` exporters** from ADOT.
- **The ADOT JS distro 0.15.0 is built on OpenTelemetry JS SDK 2.x** (`@opentelemetry/sdk-node` 0.219.0, `core` 2.8.0, `auto-instrumentations-node` 0.77.0; package engines `node >=18`). It does not use SDK 3 (`opentelemetry-js/3.1.2`), so don't mix its setup with SDK 3 package APIs.
- ADOT JS 0.15.0 adds a `SnapshotSafeIdGenerator` for Bedrock AgentCore Runtime. In Lambda, it treats empty `OTEL_EXPORTER_OTLP_*ENDPOINT` values as unset (`content/js-instrumentation/CHANGELOG.md`).

## Search tips

- "AOC" and "aws-otel-collector" both mean the ADOT Collector. The container image is `public.ecr.aws/aws-observability/aws-otel-collector`.
- AWS-built components are back-ticked in the README table: `awsxrayexporter`, `awsemfexporter`, `awsecscontainermetricsreceiver`, `awscontainerinsightreceiver`, `awsxrayreceiver`, `ecsobserver`, `awsproxy`, `sigv4authextension`.
- "Application Signals" is CloudWatch's application performance monitoring (APM) feature, enabled with `OTEL_AWS_APPLICATION_SIGNALS_ENABLED`.
- Site pages are MDX. Tags such as `<SectionSeparator />`, `<TipBox textContent="…">` and `<WarningBox>` are layout, and their text is inline. Deprecation notices live in the front matter `description` and the first TipBox or WarningBox.
