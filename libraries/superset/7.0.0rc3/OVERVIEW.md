# Apache Superset 7.0.0rc3 — overview

Apache Superset is an open-source business-intelligence web application: connect SQL
databases, build charts and dashboards without code, write SQL in SQL Lab, and embed
dashboards in other apps. This set is the official documentation at the **7.0.0rc3** git
tag (commit `c872f24`), the third release candidate for 7.0.0. **It is a pre-release**:
no stable 7.0.0 existed when it was ingested (2026-12-04); the latest stable was 6.1.0.
The docs are the Docusaurus sources from `docs/` in `github.com/apache/superset` — the
site's "Next" (unreleased) version at that tag — plus the per-database data the site
renders, the REST API spec, `UPDATING.md` and the 7.0.0 changelog.

## Layout

| Folder | What it holds |
|---|---|
| `content/user/` | End-user docs: intro, quickstart, FAQ, `using-superset/` (first dashboard, exploring data, SQL templating, embedding, number formatting, version history, recently archived, AI/MCP use, issue codes), `security/granular-export-controls.mdx` |
| `content/admin/installation/` | Architecture, Docker Compose, Docker builds, PyPI, Kubernetes (points to the Superset Kubernetes Operator), upgrading |
| `content/admin/configuration/` | `configuring-superset.mdx` (`superset_config.py`), feature flags, cache, async queries/Celery, alerts & reports, theming, SQL templating, networking, timezones, MCP server, AWS IAM, map tiles, event logging, dashboard performance |
| `content/admin/configuration/databases/` | One page per supported database (81) — driver package, SQLAlchemy URI, parameters, auth methods, feature support; `index.md` lists them all. Generated from `databases.json` |
| `content/admin/security/` | Security model and roles, securing a deployment, CVE list |
| `content/developer/` | REST API intro (`api.mdx`), `extensions/` (the extension framework), `contributing/`, `guidelines/`, `testing/`, `components/` (UI component library reference) |
| `content/sip/` | Two Superset Improvement Proposals (design documents) |
| `content/release-notes/` | `UPDATING.md` (breaking changes for every version; 7.0.0 section at the top), `7.0.0.md` (changelog of PRs), `7.0.0rc3-vote.md` (release-candidate announcement) |
| `api/` | `openapi.json` (unchanged spec) plus generated `endpoints/<tag>.md` pages and `schemas.md` |

## Where to look for…

| Task | File |
|---|---|
| Run Superset locally fast | `content/user/quickstart.mdx`, `content/admin/installation/docker-compose.mdx` |
| Production install choices | `content/admin/installation/installation-methods.mdx`, `architecture.mdx`, `pypi.mdx`, `kubernetes.mdx` |
| Upgrade to 7.0 | `content/release-notes/UPDATING.md` (section `## 7.0.0`), `content/admin/installation/upgrading-superset.mdx` |
| `superset_config.py`, `SECRET_KEY`, metadata DB | `content/admin/configuration/configuring-superset.mdx` |
| Feature flags (`FEATURE_FLAGS`) | `content/admin/configuration/feature-flags.mdx` |
| Connect a database / SQLAlchemy URI | `content/admin/configuration/databases/<engine>.md` and `index.md` |
| Caching, Celery workers, alerts & reports | `cache.mdx`, `async-queries-celery.mdx`, `alerts-reports.mdx` in `content/admin/configuration/` |
| Roles, permissions, row-level security | `content/admin/security/security.mdx`; API: `api/endpoints/security-*.md`, `row-level-security.md` |
| Hardening (Talisman, CSP, HTML sanitisation) | `content/admin/security/securing_superset.mdx` |
| Embed a dashboard (guest tokens, embedded SDK) | `content/user/using-superset/embedding.mdx`; API: `api/endpoints/embedded-dashboard.md`, `security.md` |
| Jinja templating in SQL | `content/user/using-superset/sql-templating.mdx`, `content/admin/configuration/sql-templating.mdx` |
| Theming | `content/admin/configuration/theming.mdx`; API: `api/endpoints/themes.md` |
| MCP server / AI clients | `content/admin/configuration/mcp-server.mdx`, `content/user/using-superset/using-ai-with-superset.mdx`, `content/developer/extensions/mcp.md` |
| Build an extension | `content/developer/extensions/quick-start.md`, `overview.md`, `extension-points/` |
| REST API endpoints | `api/endpoints/<resource>.md` (charts, dashboards, datasets, database, sql-lab, report-schedules…), `content/developer/api.mdx` |
| Error codes shown in the UI | `content/user/using-superset/issue-codes.mdx` |

## Version notes (7.0.0, from `UPDATING.md`)

- **Ownership and access model changed**: `owners` is replaced by `editors` for dashboards,
  charts, datasets and alerts/reports; dashboard `roles` and the `DASHBOARD_RBAC` flag are
  replaced by dashboard/chart `viewers` (enabled with `ENABLE_VIEWERS`); RLS `roles` is
  replaced by `subjects`.
- **Legacy `explore_json` chart-data pipeline removed** (breaking for third-party viz
  plugins using `useLegacyApi`).
- **Global async queries**: the `/api/v1/async_event/` API and `AsyncQueryManager` are
  removed, and several `GLOBAL_ASYNC_QUERIES_*` config keys with them.
- **Reports and thumbnails use Playwright only**: `PLAYWRIGHT_REPORTS_AND_THUMBNAILS`,
  `WEBDRIVER_TYPE` and the Selenium-only screenshot keys are removed.
- **Slack**: `ALERT_REPORT_SLACK_V2` now defaults to `True`; v1 recipients are upgraded.
- **Realtime websocket** authenticates with a short-lived ticket from
  `GET /api/v1/realtime/token/` instead of a JWT cookie; the `WEBSOCKET_JWT_COOKIE_*`
  settings are removed, and the web app and `superset-websocket` must be upgraded together.
- **URLs**: the `/superset/` route prefix was dropped from several views
  (`LegacyPrefixRedirectMiddleware` 308-redirects old paths); SQL Lab moved to `/sqllab/`.
- **Frontend**: Ant Design upgraded to antd 6 — custom CSS targeting `.ant-*` classes may
  stop matching.
- **Security additions**: password policy (`AUTH_PASSWORD_MIN_LENGTH` etc.), SSH tunnel
  host-key checking (`SSH_TUNNEL_STRICT_HOST_KEY_CHECKING`), guest-token identity
  validation, `EMBEDDED_DISABLE_PERMALINK_ORIGIN_REWRITE`, extension deny-list and
  version policy.
- **Driver extras**: `presto`, Pinot, Databricks, `cockroachdb` and `d1` extras changed
  their required packages (SQLAlchemy 2 compatibility).

## Search tips

- Configuration lives in **`superset_config.py`** (on `PYTHONPATH` or via
  `SUPERSET_CONFIG_PATH`); feature toggles are keys of the `FEATURE_FLAGS` dict.
- A "database" is a connection; a "dataset" is a table or SQL query on top of it that
  charts use; "datasource" is the generic term covering datasets (and, with
  `SEMANTIC_LAYERS`, semantic views).
- "Explore" is the chart editor; "SQL Lab" is the SQL IDE; "alerts & reports" are
  scheduled emails/Slack messages.
- Each database's support level comes from its **engine spec** (`superset.db_engine_specs.<name>`);
  the database pages list it and a feature score.
- Extra Python drivers in Docker go in `docker/requirements-local.txt`.
- Breaking changes are phrased by PR number in `UPDATING.md`; grep a config key there
  first when something "stopped working" after an upgrade.
