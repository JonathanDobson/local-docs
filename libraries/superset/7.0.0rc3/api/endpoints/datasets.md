# Superset 7.0.0rc3 — Datasets

## GET /api/v1/dataset/


Get a list of datasets

Gets a list of datasets, use Rison or JSON query parameters for filtering, sorting, pagination and  for selecting specific columns and metadata.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Items from Model | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/dataset/


Create a new dataset

Request body (application/json): `DatasetRestApi.post`

| Response | Description | Body |
|---|---|---|
| 201 | Dataset added | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/dataset/


Bulk delete datasets (soft delete, recoverable via restore, when the SOFT_DELETE feature flag is enabled; permanent otherwise)

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Dataset bulk delete | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dataset/_info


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

## GET /api/v1/dataset/distinct/{column_name}


Get distinct values from field data

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `column_name` | path | string | yes |  |
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Distinct field data | `DistincResponseSchema` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/dataset/duplicate


Duplicate a dataset

Request body (application/json): `DatasetDuplicateSchema`

| Response | Description | Body |
|---|---|---|
| 201 | Dataset duplicated | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dataset/export/


Download multiple datasets as YAML files

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Dataset export | string |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/dataset/get_or_create/


Retrieve a table by name, or create it if it does not exist

Request body (application/json): `GetOrCreateDatasetSchema`

| Response | Description | Body |
|---|---|---|
| 200 | The ID of the table | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/dataset/import/


Import dataset(s) with associated databases

Request body (multipart/form-data): object

| Response | Description | Body |
|---|---|---|
| 200 | Dataset import result | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dataset/related/{column_name}


Get related fields data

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

## GET /api/v1/dataset/related_objects/


Get charts and dashboards associated to multiple datasets

Aggregates the charts built on any of the requested datasets and the dashboards those charts appear on. Each chart and dashboard is listed once even if it depends on several of the datasets. Requested datasets the user cannot see are ignored; the response is 404 only when none of them are visible.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `q` | query | object |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | Query result | `DatasetRelatedObjectsResponse` |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## PUT /api/v1/dataset/warm_up_cache


Warm up the cache for each chart powered by the given table

Warms up the cache for the table. Note for slices a force refresh occurs. In terms of the `extra_filters` these can be obtained from records in the JSON encoded `logs.json` column associated with the `explore` action.

Request body (application/json): `DatasetCacheWarmUpRequestSchema`

| Response | Description | Body |
|---|---|---|
| 200 | Each chart's warmup status | `DatasetCacheWarmUpResponseSchema` |
| 400 | Bad request (`400`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dataset/{id_or_uuid}


Get a dataset

Get a dataset by ID

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id_or_uuid` | path | string | yes | Either the id of the dataset, or its uuid |
| `q` | query | object |  |  |
| `include_rendered_sql` | query | boolean |  | Should Jinja macros from sql, metrics and columns be rendered and included in the response |

| Response | Description | Body |
|---|---|---|
| 200 | Dataset object has been returned. | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dataset/{id_or_uuid}/related_objects


Get charts and dashboards count associated to a dataset

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `id_or_uuid` | path | string | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Query result | `DatasetRelatedObjectsResponse` |
| 401 | Unauthorized (`401`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## PUT /api/v1/dataset/{pk}


Update a dataset

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |
| `override_columns` | query | boolean |  |  |
| `If-Match` | header | string |  | Optional optimistic-concurrency guard. Pass the ``ETag`` returned by a prior read of this dataset; the update is rejected with 412 if the dataset has changed since, or with a retryable 409 if a concurrent save won a lock race (see those responses for which action each calls for). |

Request body (application/json): `DatasetRestApi.put`

| Response | Description | Body |
|---|---|---|
| 200 | Dataset changed | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 409 | A concurrent save on this dataset won a database lock race, so this conditional request could not be applied. The client's ``If-Match`` token is NOT proven stale: unlike a 412, the correct action is to retry the SAME request (with backoff; a few attempts, then surface the conflict) rather than refetch the entity for a new token. | object |
| 412 | The dataset changed since the version identified by the request's ``If-Match`` header; the update was not applied. The token is stale: refetch the entity to pick up the current version before retrying — retrying the same request unchanged will fail again (contrast the retryable 409 above). | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/dataset/{pk}


Delete a dataset (soft delete, recoverable via restore, when the SOFT_DELETE feature flag is enabled; permanent otherwise)

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Dataset delete | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/dataset/{pk}/column/{column_id}


Delete a dataset column

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The dataset pk for this column |
| `column_id` | path | integer | yes | The column id for this dataset |

| Response | Description | Body |
|---|---|---|
| 200 | Column deleted | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dataset/{pk}/drill_info/


Get dataset drill info

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The dataset ID |

| Response | Description | Body |
|---|---|---|
| 200 | Dataset drill info | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## DELETE /api/v1/dataset/{pk}/metric/{metric_id}


Delete a dataset metric

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes | The dataset pk for this column |
| `metric_id` | path | integer | yes | The metric id for this dataset |

| Response | Description | Body |
|---|---|---|
| 200 | Metric deleted | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## PUT /api/v1/dataset/{pk}/refresh


Refresh and update columns of a dataset

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pk` | path | integer | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Dataset delete | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dataset/{uuid_str}/activity/


Get a dataset's activity stream

A dataset's own edits only. Datasets have no transitive layer in V2 — chart and dashboard edits that touch this dataset do NOT appear here. ``?include=self`` and ``?include=all`` return the dataset's own edits; ``?include=related`` returns an empty stream (a dataset has no related entities to fan out to).

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | yes | Dataset UUID |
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

## GET /api/v1/dataset/{uuid_str}/versions/


Return the version history for a dataset

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | yes | Dataset UUID |

| Response | Description | Body |
|---|---|---|
| 200 | Version history ordered by oldest first | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |

## GET /api/v1/dataset/{uuid_str}/versions/{version_uuid_str}/


Read-only snapshot of the dataset at a given version

Returns the dataset's scalar fields plus reconstructed ``columns`` and ``metrics`` lists as they were at the target version. Does not modify live state.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | yes | Dataset UUID |
| `version_uuid_str` | path | string (uuid) | yes | Version UUID as returned by the list endpoint |

| Response | Description | Body |
|---|---|---|
| 200 | Snapshot of the dataset at the target version | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |

## POST /api/v1/dataset/{uuid_str}/versions/{version_uuid_str}/restore


Revert a dataset to an earlier version (non-destructive)

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid_str` | path | string (uuid) | yes | Dataset UUID |
| `version_uuid_str` | path | string (uuid) | yes | Version UUID as returned by the list-versions endpoint. Stable across retention pruning. |

| Response | Description | Body |
|---|---|---|
| 200 | Dataset was restored | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |

## POST /api/v1/dataset/{uuid}/purge


Permanently delete a soft-deleted dataset

Irreversibly remove an archived dataset and its dependents. Limited to owners and admins (same audience as restore).

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid` | path | string (uuid) | yes |  |

Request body (application/json): `DatasetPurgeRequestSchema`

| Response | Description | Body |
|---|---|---|
| 200 | Dataset permanently deleted | object |
| 400 | Bad request (`400`) | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 409 | Dataset dependency impact changed | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |

## GET /api/v1/dataset/{uuid}/purge-impact


Preview the dependency impact of purging an archived dataset

Report the charts and dashboards that depend on an archived dataset, with an impact token that must be echoed back on the purge request. Limited to owners and admins (same audience as restore).

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid` | path | string (uuid) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Dependency impact of purging the dataset | `DatasetPurgeImpactSchema` |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 500 | Fatal error (`500`) | object |

## POST /api/v1/dataset/{uuid}/restore


Restore a soft-deleted dataset

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `uuid` | path | string (uuid) | yes |  |

| Response | Description | Body |
|---|---|---|
| 200 | Dataset restored | object |
| 401 | Unauthorized (`401`) | object |
| 403 | Forbidden (`403`) | object |
| 404 | Not found (`404`) | object |
| 422 | Could not process entity (`422`) | object |
| 500 | Fatal error (`500`) | object |
