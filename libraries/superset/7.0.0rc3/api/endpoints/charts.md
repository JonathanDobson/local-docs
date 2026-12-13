# Superset 7.0.0rc3 — Charts

## GET /api/v1/chart/


Get a list of charts

Gets a list of charts, use Rison or JSON query parameters for filtering, sorting, pagination and  for selecting specific columns and metadata.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  | Rison-encoded list query. viz_type_order may contain up to 256 unique visualization type slugs, each at most 250 characters, in the display-name order to use when sorting by viz_type. |

| Response | Description | Body |
|---|---|---|
| 200 | Charts | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/chart/


Create a new chart

Request body (application/json): `ChartRestApi.post`

| Response | Description | Body |
|---|---|---|
| 201 | Chart added | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/chart/


Bulk delete charts (soft delete, recoverable via restore, when the SOFT_DELETE feature flag is enabled; permanent otherwise)

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Charts bulk delete | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/chart/_info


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

## POST /api/v1/chart/data


Return payload data response for the given query

Takes a query context constructed in the client and returns payload data response for the given query.

Request body (application/json): `ChartDataQueryContextSchema`

| Response | Description | Body |
|---|---|---|
| 200 | Query result | `ChartDataResponseSchema` |
| 202 | Async job details | `ChartDataAsyncResponseSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/chart/export/


Download multiple charts as YAML files

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | A zip file with chart(s), dataset(s) and database(s) as YAML | string (binary) |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/chart/favorite_status/


Check favorited charts for current user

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

## POST /api/v1/chart/import/


Import chart(s) with associated datasets and databases

Request body (multipart/form-data): object

| Response | Description | Body |
|---|---|---|
| 200 | Chart import result | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/chart/related/{column_name}


Get related fields data

Get a list of all possible related entities for a chart. Use `editors` as the `column_name` parameter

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

## PUT /api/v1/chart/warm_up_cache


Warm up the cache for the chart

Warms up the cache for the chart. Note for slices a force refresh occurs. In terms of the `extra_filters` these can be obtained from records in the JSON encoded `logs.json` column associated with the `explore` action.

Request body (application/json): `ChartCacheWarmUpRequestSchema`

| Response | Description | Body |
|---|---|---|
| 200 | Each chart's warmup status | `ChartCacheWarmUpResponseSchema` |
| 400 | Bad request (`400`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/chart/{id_or_uuid}


Get a chart detail information

Get a chart

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id_or_uuid` | path | string | yes | Either the id of the chart, or its uuid |

| Response | Description | Body |
|---|---|---|
| 200 | Chart | object |
| 302 | Redirects to the current digest |  |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |

## PUT /api/v1/chart/{pk}


Update a chart

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

Request body (application/json): `ChartRestApi.put`

| Response | Description | Body |
|---|---|---|
| 200 | Chart changed | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/chart/{pk}


Delete a chart (soft delete, recoverable via restore, when the SOFT_DELETE feature flag is enabled; permanent otherwise)

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Chart delete | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/chart/{pk}/cache_screenshot/


Compute and cache a screenshot

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Chart async result | `ChartCacheScreenshotResponseSchema` |
| 202 | Chart screenshot task created | `ChartCacheScreenshotResponseSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/chart/{pk}/data/


Return payload data response for a chart

Takes a chart ID and uses the query context stored when the chart was saved to return payload data response. When filters_dashboard_id is provided, the chart's compiled SQL includes in scope dashboard filter default values.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The chart ID |
| `format` | query | string |  | The format in which the data should be returned |
| `type` | query | string |  | The type in which the data should be returned |
| `force` | query | boolean |  | Should the queries be forced to load from the source |
| `filters_dashboard_id` | query | integer |  | Dashboard ID whose filter defaults should be applied to the chart's query context. The chart must belong to the specified dashboard. Only in scope filters with static default values are applied; filters that require a database query (I.E. defaultToFirstItem) or have no default are reported in the dashboard_filters response metadata. |

| Response | Description | Body |
|---|---|---|
| 200 | Query result | `ChartDataResponseSchema` |
| 202 | Async job details | `ChartDataAsyncResponseSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/chart/{pk}/deck_layers/


Get the sub-layer charts declared by a deck.gl Multiple Layers chart

Multiple Layers charts (viz_type "deck_multi") reference other saved charts as layers via their `deck_slices` config, but those layer charts typically sit on no dashboard of their own, so a per-layer `GET /api/v1/chart/<id>` can 404 for a principal (e.g. an embedded guest) who is only entitled to the container. This endpoint gates on the container chart and resolves the layers it declares, mirroring the access the legacy explore_json pipeline granted server-side.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The id of the Multiple Layers container chart |

| Response | Description | Body |
|---|---|---|
| 200 | The container's declared layer charts | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/chart/{pk}/favorites/


Mark the chart as favorite for the current user

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Chart added to favorites | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/chart/{pk}/favorites/


Remove the chart from the user favorite list

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Chart removed from favorites | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/chart/{pk}/screenshot/{digest}/


Get a computed screenshot from cache

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |
| `digest` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Chart screenshot image | string (binary) |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/chart/{pk}/thumbnail/{digest}/


Get chart thumbnail

Compute or get already computed chart thumbnail from cache.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |
| `digest` | path | string | yes | A hex digest that makes this chart unique |

| Response | Description | Body |
|---|---|---|
| 200 | Chart thumbnail image | string (binary) |
| 302 | Redirects to the current digest |  |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/chart/{uuid_str}/activity/


Activity stream — chart own edits + datasets the chart pointed at during association

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | yes | Chart UUID |
| `since` | query | string (date-time) |  |  |
| `until` | query | string (date-time) |  |  |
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

## GET /api/v1/chart/{uuid_str}/versions/


Return the version history for a chart

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | yes | Chart UUID |

| Response | Description | Body |
|---|---|---|
| 200 | Version history ordered by oldest first | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |

## GET /api/v1/chart/{uuid_str}/versions/{version_uuid_str}/


Read-only snapshot of the chart at a given version

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | yes | Chart UUID |
| `version_uuid_str` | path | string (uuid) | yes | Version UUID as returned by the list endpoint |

| Response | Description | Body |
|---|---|---|
| 200 | Snapshot of the chart at the target version | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |

## POST /api/v1/chart/{uuid_str}/versions/{version_uuid_str}/restore


Revert a chart to an earlier version (non-destructive)

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | yes | Chart UUID |
| `version_uuid_str` | path | string (uuid) | yes | Version UUID as returned by the list-versions endpoint. Stable across retention pruning. |

| Response | Description | Body |
|---|---|---|
| 200 | Chart was restored | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |

## POST /api/v1/chart/{uuid}/purge


Permanently delete a soft-deleted chart

Irreversibly remove an archived chart and its dependents. Limited to owners and admins (same audience as restore).

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid` | path | string (uuid) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Chart permanently deleted | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/chart/{uuid}/restore


Restore a soft-deleted chart

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid` | path | string (uuid) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Chart restored | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |
