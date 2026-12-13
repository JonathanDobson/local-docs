# Superset 7.0.0rc3 — Dashboards

## GET /api/v1/dashboard/


Get a list of dashboards

Gets a list of dashboards, use Rison or JSON query parameters for filtering, sorting, pagination and  for selecting specific columns and metadata.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Dashboards | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/dashboard/


Create a new dashboard

Request body (application/json): `DashboardRestApi.post`

| Response | Description | Body |
|---|---|---|
| 201 | Dashboard added | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/dashboard/


Bulk delete dashboards (soft delete, recoverable via restore, when the SOFT_DELETE feature flag is enabled; permanent otherwise)

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard bulk delete | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dashboard/_info


Get metadata information about this API resource

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Item from Model | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dashboard/export/


Download multiple dashboards as YAML files

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard export | string |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dashboard/favorite_status/


Check favorited dashboards for current user

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | None | `GetFavStarIdsSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/dashboard/import/


Import dashboard(s) with associated charts/datasets/databases

Request body (multipart/form-data): object

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard import result | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dashboard/related/{column_name}


Get related fields data

Get a list of all possible related entities for a dashboard

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `column_name` | path | string | yes |  |
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Related column data | `RelatedResponseSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dashboard/{id_or_slug}


Get a dashboard detail information

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id_or_slug` | path | string | yes | Either the id of the dashboard, or its slug |
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |

## GET /api/v1/dashboard/{id_or_slug}/charts


Get a dashboard's chart definitions.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id_or_slug` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard chart definitions | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |

## POST /api/v1/dashboard/{id_or_slug}/copy/


Create a copy of an existing dashboard

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id_or_slug` | path | string | yes | The dashboard id or slug |

Request body (application/json): `DashboardCopySchema`

| Response | Description | Body |
|---|---|---|
| 200 | Id of new dashboard and last modified time | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dashboard/{id_or_slug}/datasets


Get dashboard's datasets

Returns a list of a dashboard's datasets. Each dataset includes only the information necessary to render the dashboard's charts.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id_or_slug` | path | string | yes | Either the id of the dashboard, or its slug |

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard dataset definitions | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |

## GET /api/v1/dashboard/{id_or_slug}/embedded


Get the dashboard's embedded configuration

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id_or_slug` | path | string | yes | The dashboard id or slug |

| Response | Description | Body |
|---|---|---|
| 200 | Result contains the embedded dashboard config | object |
| 401 | Unauthorized (`401`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/dashboard/{id_or_slug}/embedded


Set a dashboard's embedded configuration

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id_or_slug` | path | string | yes | The dashboard id or slug |

Request body (application/json): `EmbeddedDashboardConfig`

| Response | Description | Body |
|---|---|---|
| 200 | Successfully set the configuration | object |
| 401 | Unauthorized (`401`) | object |
| 500 | Fatal error (`500`) | object |

## PUT /api/v1/dashboard/{id_or_slug}/embedded


Sets a dashboard's embedded configuration.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id_or_slug` | path | string | yes | The dashboard id or slug |

Request body (application/json): `EmbeddedDashboardConfig`

| Response | Description | Body |
|---|---|---|
| 200 | Successfully set the configuration | object |
| 401 | Unauthorized (`401`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/dashboard/{id_or_slug}/embedded


Delete a dashboard's embedded configuration

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id_or_slug` | path | string | yes | The dashboard id or slug |

| Response | Description | Body |
|---|---|---|
| 200 | Successfully removed the configuration | object |
| 401 | Unauthorized (`401`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dashboard/{id_or_slug}/tabs


Get dashboard's tabs

Returns a list of a dashboard's tabs and dashboard's nested tree structure for associated tabs.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id_or_slug` | path | string | yes | Either the id of the dashboard, or its slug |

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard tabs | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |

## PUT /api/v1/dashboard/{pk}


Update a dashboard

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

Request body (application/json): `DashboardRestApi.put`

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard changed | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/dashboard/{pk}


Delete a dashboard (soft delete, recoverable via restore, when the SOFT_DELETE feature flag is enabled; permanent otherwise)

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard deleted | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/dashboard/{pk}/cache_dashboard_screenshot/


Compute and cache a screenshot

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

Request body (application/json): `DashboardScreenshotPostSchema`

| Response | Description | Body |
|---|---|---|
| 200 | Existing dashboard screenshot task status | `DashboardCacheScreenshotResponseSchema` |
| 202 | Dashboard async result | `DashboardCacheScreenshotResponseSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |
| 503 | Screenshot cache unavailable |  |

## PUT /api/v1/dashboard/{pk}/chart_customizations


Update chart customizations configuration for a dashboard.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

Request body (application/json): `DashboardChartCustomizationsConfigUpdateSchema`

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard chart customizations updated | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## PUT /api/v1/dashboard/{pk}/colors


Update colors configuration for a dashboard.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |
| `mark_updated` | query | boolean |  |  |

Request body (application/json): `DashboardColorsConfigUpdateSchema`

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard colors updated | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dashboard/{pk}/export_as_example/


Export dashboard as example bundle

Exports a dashboard with its charts and datasets in the example format used by the Superset example loading system. The export includes Parquet data files and YAML configuration files.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The dashboard id |
| `export_data` | query | boolean |  | Whether to include Parquet data files |
| `sample_rows` | query | integer |  | Limit data export to this many rows per dataset |

| Response | Description | Body |
|---|---|---|
| 200 | Example bundle ZIP file | string (binary) |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/dashboard/{pk}/export_xlsx/


Export dashboard chart data to Excel

Enqueues an async task that writes each chart's data to its own worksheet, uploads the .xlsx to S3, and emails the requesting user a pre-signed download link. Returns immediately with a job id.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The dashboard id |

Request body (application/json): `DashboardExportXlsxPostSchema`

| Response | Description | Body |
|---|---|---|
| 202 | Export task accepted | `DashboardExportXlsxResponseSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |
| 501 | Excel export is not configured on this server |  |

## POST /api/v1/dashboard/{pk}/favorites/


Mark the dashboard as favorite for the current user

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard added to favorites | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/dashboard/{pk}/favorites/


Remove the dashboard from the user favorite list

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard removed from favorites | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## PUT /api/v1/dashboard/{pk}/filters


Update native filters configuration for a dashboard.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

Request body (application/json): `DashboardNativeFiltersConfigUpdateSchema`

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard native filters updated | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dashboard/{pk}/screenshot/{digest}/


Get a computed screenshot from cache

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |
| `digest` | path | string | yes |  |
| `download_format` | query | string enum: png, pdf |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard thumbnail image | string (binary) |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dashboard/{pk}/thumbnail/{digest}/


Get dashboard's thumbnail

Computes async or get already computed dashboard thumbnail from cache.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |
| `digest` | path | string | yes | A hex digest that makes this dashboard unique |

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard thumbnail image | string (binary) |
| 202 | Thumbnail does not exist on cache, fired async to compute | object |
| 302 | Redirects to the current digest |  |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dashboard/{uuid_str}/activity/


Activity stream — dashboard own edits + transitive chart-on-dashboard and dataset-via-chart edits, time-bounded by association windows

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | yes | Dashboard UUID |
| `since` | query | string (date-time) |  | Lower bound on issued_at (ISO 8601, UTC) |
| `until` | query | string (date-time) |  | Upper bound on issued_at (ISO 8601, UTC) |
| `include` | query | string enum: self, related, all |  |  |
| `q` | query | string |  | Case-insensitive search over the full history (summary, entity name, kind, path, values) — applied before pagination, so `count` reflects the matches. |
| `page` | query | integer |  |  |
| `page_size` | query | integer |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Activity stream ordered newest-first | `ActivityResponse` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |

## GET /api/v1/dashboard/{uuid_str}/versions/


Return the version history for a dashboard

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | yes | Dashboard UUID |

| Response | Description | Body |
|---|---|---|
| 200 | Version history ordered by oldest first | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |

## GET /api/v1/dashboard/{uuid_str}/versions/{version_uuid_str}/


Read-only snapshot of the dashboard at a given version

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | yes | Dashboard UUID |
| `version_uuid_str` | path | string (uuid) | yes | Version UUID as returned by the list endpoint |
| `include_restore_impact` | query | boolean |  | Include the current count of charts a restore would detach |

| Response | Description | Body |
|---|---|---|
| 200 | Snapshot of the dashboard at the target version | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |

## POST /api/v1/dashboard/{uuid_str}/versions/{version_uuid_str}/restore


Revert a dashboard to an earlier version (non-destructive)

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | yes | Dashboard UUID |
| `version_uuid_str` | path | string (uuid) | yes | Version UUID as returned by the list-versions endpoint. Stable across retention pruning. |

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard was restored | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |

## POST /api/v1/dashboard/{uuid}/purge


Permanently delete a soft-deleted dashboard

Irreversibly remove an archived dashboard and its dependents. Limited to owners and admins (same audience as restore).

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid` | path | string (uuid) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard permanently deleted | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/dashboard/{uuid}/restore


Restore a soft-deleted dashboard

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid` | path | string (uuid) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Dashboard restored | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |
