# Superset 7.0.0rc3 — schemas

## ActivityChangedBy

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string |  |  |
| `id` | integer |  |  |
| `last_name` | string |  |  |

## ActivityImpact

| Field | Type | Required | Description |
|---|---|---|---|
| `affected_charts` | array of `ActivityImpactChart` |  | The affected sibling charts (id + name), sorted by name — the detail behind the ``charts`` count, rendered as the rollup entry's hover tooltip. Capped at 50 entries per record; ``charts`` always carries the full count. |
| `charts` | integer |  | Number of sibling charts on the path entity affected by the same related-record change at this transaction. |

## ActivityImpactChart

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  | Chart id. |
| `name` | string |  | Chart name at the change's transaction — it may differ from the live name if the chart was renamed since. |

## ActivityRecord

| Field | Type | Required | Description |
|---|---|---|---|
| `action_kind` | string enum: clone, import, restore, None |  | Transaction-level avenue that produced this record's batch: ``restore`` / ``import`` / ``clone``. ``null`` for ordinary saves. All records sharing a ``transaction_id`` share the same action_kind. The schema's third ``*_kind`` column (entity_kind / kind / action_kind), at transaction scope. |
| `changed_by` | allOf(`ActivityChangedBy`) |  | User who produced the change, or ``null`` when the saving user no longer exists in ``ab_user``. |
| `entity_deleted` | boolean |  | True iff the source entity is hard-deleted (no live row by ``entity_id``). False for live and soft-deleted entities. |
| `entity_deletion_state` | string enum: soft_deleted, None |  | Present when the source entity has non-null ``deleted_at`` Absent or ``null`` otherwise. |
| `entity_kind` | string enum: dashboard, chart, dataset |  | User-facing kind of the source entity: one of ``"dashboard"`` / ``"chart"`` / ``"dataset"``. |
| `entity_name` | string |  | Name of the source entity *at the time of the change* — denormalized from the validity-strategy shadow row. Survives entity rename / delete. |
| `entity_uuid` | string |  | UUID of the source entity; ``null`` only when ``entity_deleted: true`` (the entity has been hard-deleted since the change was recorded). |
| `first_tracked_save` | boolean |  | True when this record's transaction is the entity's FIRST tracked save (first UPDATE after the retroactive baseline). Such transactions can carry dozens of params-normalization records for entities that predate versioning; clients use the marker to collapse them rather than render each delta as a user edit. Matched against the LIVE row's (id, uuid), so it is always false for hard-deleted entities (no live row) and for shadow rows predating the entity's current uuid. |
| `from_value` | object |  | Prior value; ``null`` = didn't exist. |
| `impact` | allOf(`ActivityImpact`) |  | Optional dependent-count for ``source: "related"`` records — e.g., ``{"charts": 4}`` for a dataset edit that affected 4 charts on the path dashboard at the change's transaction. Absent for ``source: "self"`` records and for related records without dependents. |
| `issued_at` | string (date-time) |  | UTC timestamp; primary ordering key (DESC). |
| `kind` | string enum: filter, metric, dimension, column, chart, row, tab, tabs, header, markdown, divider, time_range |  | Content category — what kind of thing changed. ``field`` is the fallback for scalar changes without a more specific category. Per-record. |
| `operation` | string enum: add, remove, move, edit, update, announce |  | Per-record verb: ``add`` / ``remove`` / ``move`` / ``edit``. Explicit instead of inferred from ``from_value`` / ``to_value`` null-tests. ``move`` only fires for layout records. |
| `path` | array of string |  | Pure navigation address — no verb or kind embedded. Examples: ``['slice_name']``, ``['params', 'adhoc_filters', 'country']``, ``['CHART-x']`` for a layout add/remove/move, ``['HEADER-y', 'text']`` for a layout edit leaf. The verb lives in ``operation``, the element type in ``kind``. |
| `source` | string enum: self, related |  | ``"self"`` if ``(entity_kind, entity_id)`` matches the path entity; else ``"related"``. Drives the frontend's no-group-under-save rendering rule. |
| `summary` | string |  | Synthesized headline for ``source: "related"`` records — e.g., ``"Dataset updated: Sales Transactions"``. Empty string for ``source: "self"`` records, except ``__meta__`` self records (e.g. restore announcements), which carry their own headline. |
| `to_value` | object |  | New value; ``null`` = removed. |
| `transaction_id` | integer |  | Stable secondary ordering key; never reused. |
| `version_uuid` | string |  | Stable UUIDv5 identifier for the source version (``derive_version_uuid(entity_uuid, transaction_id)``). Identical to what ``/versions/<version_uuid>/`` would return for the same change. |

## ActivityResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `count` | integer |  | Total record count across all pages (the filtered + denormalized stream), not just the current page. When ``truncated`` is true this is a floor (the count within the fetched window), not the absolute total. |
| `result` | array of `ActivityRecord` |  |  |
| `truncated` | boolean |  | True when the request hit the per-request fetch ceiling and older records exist beyond the returned window. Narrow the time range (``since``/``until``) to see them. |

## AdvancedDataTypeSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `display_value` | string |  | The string representation of the parsed values |
| `error_message` | string |  |  |
| `valid_filter_operators` | array of string |  |  |
| `values` | array of string |  |  |

## AnnotationLayer

| Field | Type | Required | Description |
|---|---|---|---|
| `annotationType` | string enum: FORMULA, INTERVAL, EVENT, TIME_SERIES |  | Type of annotation layer |
| `color` | string |  | Layer color |
| `descriptionColumns` | array of string |  | Columns to use as the description. If none are provided, all will be shown. |
| `hideLine` | boolean |  | Should line be hidden. Only applies to line annotations |
| `intervalEndColumn` | string |  | Column containing end of interval. Only applies to interval layers |
| `name` | string | yes | Name of layer |
| `opacity` | string enum: , opacityLow, opacityMedium, opacityHigh, None |  | Opacity of layer |
| `overrides` | object |  | which properties should be overridable |
| `show` | boolean | yes | Should the layer be shown |
| `showLabel` | boolean |  | Should the label always be shown |
| `showMarkers` | boolean | yes | Should markers be shown. Only applies to line annotations. |
| `sourceType` | string enum: , line, NATIVE, table |  | Type of source for annotation data |
| `style` | string enum: dashed, dotted, solid, longDashed |  | Line style. Only applies to time-series annotations |
| `timeColumn` | string |  | Column with event date or interval start date |
| `titleColumn` | string |  | Column with title |
| `value` | object | yes | For formula annotations, this contains the formula. For other types, this is the primary key of the source object. |
| `width` | number |  | Width of annotation line |

## AnnotationLayerRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `descr` | string |  |  |
| `id` | integer |  |  |
| `name` | string |  |  |

## AnnotationLayerRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `changed_by` | `AnnotationLayerRestApi.get_list.User1` |  |  |
| `changed_on` | string (date-time) |  |  |
| `changed_on_delta_humanized` | object |  |  |
| `created_by` | `AnnotationLayerRestApi.get_list.User` |  |  |
| `created_on` | string (date-time) |  |  |
| `descr` | string |  |  |
| `id` | integer |  |  |
| `name` | string |  |  |

## AnnotationLayerRestApi.get_list.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `last_name` | string | yes |  |

## AnnotationLayerRestApi.get_list.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `last_name` | string | yes |  |

## AnnotationLayerRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `descr` | string |  | Give a description for this annotation layer |
| `name` | string | yes | The annotation layer name |

## AnnotationLayerRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `descr` | string |  | Give a description for this annotation layer |
| `name` | string |  | The annotation layer name |

## AnnotationRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `end_dttm` | string (date-time) |  |  |
| `id` | integer |  |  |
| `json_metadata` | string |  |  |
| `layer` | `AnnotationRestApi.get.AnnotationLayer` | yes |  |
| `long_descr` | string |  |  |
| `short_descr` | string |  |  |
| `start_dttm` | string (date-time) |  |  |

## AnnotationRestApi.get.AnnotationLayer

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  |

## AnnotationRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `changed_by` | `AnnotationRestApi.get_list.User` |  |  |
| `changed_on_delta_humanized` | object |  |  |
| `created_by` | `AnnotationRestApi.get_list.User1` |  |  |
| `end_dttm` | string (date-time) |  |  |
| `id` | integer |  |  |
| `long_descr` | string |  |  |
| `short_descr` | string |  |  |
| `start_dttm` | string (date-time) |  |  |

## AnnotationRestApi.get_list.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |

## AnnotationRestApi.get_list.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |

## AnnotationRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `end_dttm` | string (date-time) | yes | The annotation end date time |
| `json_metadata` | string |  | JSON metadata |
| `long_descr` | string |  | A long description |
| `short_descr` | string | yes | A short description |
| `start_dttm` | string (date-time) | yes | The annotation start date time |

## AnnotationRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `end_dttm` | string (date-time) |  | The annotation end date time |
| `json_metadata` | string |  | JSON metadata |
| `long_descr` | string |  | A long description |
| `short_descr` | string |  | A short description |
| `start_dttm` | string (date-time) |  | The annotation start date time |

## AvailableDomainsSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `domains` | array of string |  |  |

## CacheInvalidationRequestSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `datasource_uids` | array of string |  | The uid of the dataset/datasource this new chart will use. A complete datasource identification needs `datasource_uid` |
| `datasources` | array of `Datasource` |  | A list of the data source and database names |

## CacheRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## CacheRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## CacheRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## CacheRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## CatalogsResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `result` | array of string |  |  |

## ChartCacheScreenshotResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `cache_key` | string |  | The cache key |
| `chart_url` | string |  | The url to render the chart |
| `image_url` | string |  | The url to fetch the screenshot |
| `task_status` | string |  | The status of the async screenshot |
| `task_updated_at` | string |  | The timestamp of the last change in status |

## ChartCacheWarmUpRequestSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `chart_id` | integer | yes | The ID of the chart to warm up cache for |
| `dashboard_id` | integer |  | The ID of the dashboard to get filters for when warming cache |
| `extra_filters` | string |  | Extra filters to apply when warming up cache |

## ChartCacheWarmUpResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `result` | array of `ChartCacheWarmUpResponseSingle` |  | A list of each chart's warmup status and errors if any |

## ChartCacheWarmUpResponseSingle

| Field | Type | Required | Description |
|---|---|---|---|
| `chart_id` | integer |  | The ID of the chart the status belongs to |
| `viz_error` | string |  | Error that occurred when warming cache for chart |
| `viz_status` | string |  | Status of the underlying query for the viz |

## ChartDataAdhocMetricSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `aggregate` | string enum: AVG, COUNT, COUNT_DISTINCT, MAX, MIN, SUM, MEDIAN, STDDEV_SAMP, VAR_SAMP |  | Aggregation operator.Only required for simple expression types. |
| `column` | `ChartDataColumn` |  |  |
| `expressionType` | string enum: SIMPLE, SQL | yes | Simple or SQL metric |
| `hasCustomLabel` | boolean |  | When false, the label will be automatically generated based on the aggregate expression. When true, a custom label has to be specified. |
| `isExtra` | boolean |  | Indicates if the filter has been added by a filter component as opposed to being a part of the original query. |
| `label` | string |  | Label for the metric. Is automatically generated unlesshasCustomLabel is true, in which case label must be defined. |
| `optionName` | string |  | Unique identifier. Can be any string value, as long as all metrics have a unique identifier. If undefined, a random namewill be generated. |
| `sqlExpression` | string |  | The metric as defined by a SQL aggregate expression. Only required for SQL expression type. |
| `timeGrain` | string |  | Optional time grain for temporal filters |

## ChartDataAggregateOptionsSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `aggregates` | object |  | The keys are the name of the aggregate column to be created, and the values specify the details of how to apply the aggregation. If an operator requires additional options, these can be passed here to be unpacked in the operator call. The following numpy operators are supported: average, argmin, argmax, cumsum, cumprod, max, mean, median, nansum, nanmin, nanmax, nanmean, nanmedian, min, percentile, prod, product, std, sum, var. Any options required by the operator can be passed to the `options` object. In the example, a new column `first_quantile` is created based on values in the column `my_col` using the `percentile` operator with the `q=0.25` parameter. |
| `groupby` | array of string | yes |  |

## ChartDataAsyncResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `cursor` | string |  | Status-changes recovery cursor captured before any task was created. The client polls `/api/v1/task/status_changes` from it and is guaranteed to observe each task's completion. |
| `tab_id` | string |  | The per-client (e.g. browser-tab) id echoed back when the caller advertised one, so a later cancel detaches exactly that client. Absent when the caller supplied none. |
| `task_ids` | array of string |  | UUIDs of the scheduled GTF tasks (one per QueryObject that missed the cache), in query order. The client polls `/api/v1/task/status_changes`, aggregates these tasks' statuses, and re-issues this request once they all succeed. |

## ChartDataBoxplotOptionsSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `groupby` | array of string |  |  |
| `metrics` | array of |  | Aggregate expressions. Metrics can be passed as both references to datasource metrics (strings), or ad-hoc metricswhich are defined only within the query object. See `ChartDataAdhocMetricSchema` for the structure of ad-hoc metrics. When metrics is undefined or null, the query is executed without a groupby. However, when metrics is an array (length >= 0), a groupby clause is added to the query. |
| `percentiles` | object |  | Upper and lower percentiles for percentile whisker type. |
| `whisker_type` | string enum: tukey, min/max, percentile | yes | Whisker type. Any numpy function will work. |

## ChartDataColumn

| Field | Type | Required | Description |
|---|---|---|---|
| `column_name` | string |  | The name of the target column |
| `type` | string |  | Type of target column |

## ChartDataContributionOptionsSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `orientation` | string enum: row, column | yes | Should cell values be calculated across the row or column. |

## ChartDataDatasource

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | object | yes | Datasource id or uuid |
| `type` | string enum: table, dataset, query, saved_query, view, semantic_view |  | Datasource type |

## ChartDataExtras

| Field | Type | Required | Description |
|---|---|---|---|
| `column_order` | array of string |  | Ordered list of column names for result ordering. Used to preserve user's column reordering (including mixed dimension columns and metrics) |
| `having` | string |  | HAVING clause to be added to aggregate queries using AND operator. |
| `instant_time_comparison_range` | string |  | This is only set using the new time comparison controls that is made available in some plugins behind the experimental feature flag. |
| `relative_end` | string enum: today, now |  | End time for relative time deltas. Default: `config["DEFAULT_RELATIVE_START_TIME"]` |
| `relative_start` | string enum: today, now |  | Start time for relative time deltas. Default: `config["DEFAULT_RELATIVE_START_TIME"]` |
| `time_grain_sqla` | string |  | To what level of granularity should the temporal column be aggregated. Supports [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#Durations) durations. |
| `transpile_to_dialect` | boolean |  | If true, WHERE/HAVING clauses will be transpiled to the target database dialect using SQLGlot. |
| `where` | string |  | WHERE clause to be added to queries using AND operator. |

## ChartDataFilter

| Field | Type | Required | Description |
|---|---|---|---|
| `col` | object | yes | The column to filter by. Can be either a string (physical or saved expression) or an object (adhoc column) |
| `grain` | string |  | Optional time grain for temporal filters |
| `isExtra` | boolean |  | Indicates if the filter has been added by a filter component as opposed to being a part of the original query. |
| `op` | string enum: ==, !=, >, <, >=, <=, LIKE, NOT LIKE, ILIKE, NOT ILIKE, IS NULL, IS NOT NULL | yes | The comparison operator. |
| `val` | object |  | The value or values to compare against. Can be a string, integer, decimal, None or list, depending on the operator. |

## ChartDataGeodeticParseOptionsSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `altitude` | string |  | Name of target column for decoded altitude. If omitted, altitude information in geodetic string is ignored. |
| `geodetic` | string | yes | Name of source column containing geodetic point strings |
| `latitude` | string | yes | Name of target column for decoded latitude |
| `longitude` | string | yes | Name of target column for decoded longitude |

## ChartDataGeohashDecodeOptionsSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `geohash` | string | yes | Name of source column containing geohash string |
| `latitude` | string | yes | Name of target column for decoded latitude |
| `longitude` | string | yes | Name of target column for decoded longitude |

## ChartDataGeohashEncodeOptionsSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `geohash` | string | yes | Name of target column for encoded geohash string |
| `latitude` | string | yes | Name of source latitude column |
| `longitude` | string | yes | Name of source longitude column |

## ChartDataPivotOptionsSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `aggregates` | object |  | The keys are the name of the aggregate column to be created, and the values specify the details of how to apply the aggregation. If an operator requires additional options, these can be passed here to be unpacked in the operator call. The following numpy operators are supported: average, argmin, argmax, cumsum, cumprod, max, mean, median, nansum, nanmin, nanmax, nanmean, nanmedian, min, percentile, prod, product, std, sum, var. Any options required by the operator can be passed to the `options` object. In the example, a new column `first_quantile` is created based on values in the column `my_col` using the `percentile` operator with the `q=0.25` parameter. |
| `column_fill_value` | string |  | Value to replace missing pivot columns names with. |
| `columns` | array of string |  | Columns to group by on the table columns |
| `drop_missing_columns` | boolean |  | Do not include columns whose entries are all missing (default: `true`). |
| `index` | array of string | yes | Columns to group by on the table index (=rows) |
| `marginal_distribution_name` | string |  | Name of marginal distribution row/column. (default: `All`) |
| `marginal_distributions` | boolean |  | Add totals for row/column. (default: `false`) |
| `metric_fill_value` | number |  | Value to replace missing values with in aggregate calculations. |

## ChartDataPostProcessingOperation

| Field | Type | Required | Description |
|---|---|---|---|
| `operation` | string | yes | Post processing operation type |
| `options` | object |  | Options specifying how to perform the operation. Please refer to the respective post processing operation option schemas. For example, `ChartDataPostProcessingOperationOptions` specifies the required options for the pivot operation. |

## ChartDataProphetOptionsSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `confidence_interval` | number | yes | Width of predicted confidence interval |
| `daily_seasonality` | object |  | Should daily seasonality be applied. An integer value will specify Fourier order of seasonality, `None` will automatically detect seasonality. |
| `index` | string |  | Name of the column holding the x-axis data. Defaults to `__timestamp`. |
| `periods` | integer | yes | Time periods (in units of `time_grain`) to predict into the future |
| `time_grain` | string enum: PT1S, PT5S, PT30S, PT1M, PT5M, PT10M, PT15M, PT30M, PT0.5H, PT1H, PT6H, P1D | yes | Time grain used to specify time period increments in prediction. Supports [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601#Durations) durations. |
| `weekly_seasonality` | object |  | Should weekly seasonality be applied. An integer value will specify Fourier order of seasonality, `None` will automatically detect seasonality. |
| `yearly_seasonality` | object |  | Should yearly seasonality be applied. An integer value will specify Fourier order of seasonality, `None` will automatically detect seasonality. |

## ChartDataQueryContextSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `async_mode` | boolean |  | Opt this request into asynchronous execution on the Global Task Framework (requires the GLOBAL_ASYNC_QUERIES feature flag). When true the response is HTTP 202 with the query task ids to poll; when absent or false the query runs synchronously (HTTP 200). Default: `false`. |
| `custom_cache_timeout` | integer |  | Override the default cache timeout |
| `datasource` | `ChartDataDatasource` |  |  |
| `force` | boolean |  | Should the queries be forced to load from the source. Default: `false` |
| `force_nonce` | string |  | Forced-refresh idempotency token for a single-query request: the async task's UUID (as returned in the 202 `task_ids`). Sent on the synchronous read-back of a forced refresh so it reads the result the task warmed instead of recomputing; concurrent refreshes joining the same shared task read back under the same token. Multi-query requests set the per-query `force_nonce` on each query instead. Ignored when `force` is false. |
| `form_data` | object |  |  |
| `queries` | array of `ChartDataQueryObject` |  |  |
| `result_format` | object enum: csv, json, xlsx, arrow |  |  |
| `result_type` | object enum: columns, full, query, results, samples, timegrains, post_processed, drill_detail |  |  |
| `tab_id` | string |  | Opaque per-browser-tab id (see the frontend `getTabId`). On an async request it ref-counts this tab as a consumer of the shared chart-data task so a cancel/navigate-away from one tab doesn't abort a task another tab still awaits. Read by the API as a request-level routing hint; not part of the query context. |

## ChartDataQueryObject

| Field | Type | Required | Description |
|---|---|---|---|
| `annotation_layers` | array of `AnnotationLayer` |  | Annotation layers to apply to chart |
| `applied_time_extras` | object |  | A mapping of temporal extras that have been applied to the query |
| `apply_fetch_values_predicate` | boolean |  | Add fetch values predicate (where clause) to query if defined in datasource |
| `columns` | array of |  | Columns which to select in the query. |
| `datasource` | allOf(`ChartDataDatasource`) |  |  |
| `extras` | allOf(`ChartDataExtras`) |  | Extra parameters to add to the query. |
| `filters` | array of `ChartDataFilter` |  |  |
| `force_nonce` | string |  | Per-query forced-refresh idempotency token: the async task's UUID (as returned in the 202 `task_ids`, in query order). Sent on the synchronous read-back of a forced refresh so it reads the result the task warmed instead of recomputing. Because the token is the task's identity, concurrent refreshes joining the same shared task read back under the same token. Ignored when `force` is false. |
| `granularity` | string |  | Name of temporal column used for time filtering. |
| `granularity_sqla` | string |  | Name of temporal column used for time filtering for SQL datasources. This field is deprecated, use `granularity` instead. |
| `group_others_when_limit_reached` | boolean |  | When true, groups remaining series into an 'Others' category when series limit is reached. Prevents incomplete data. |
| `groupby` | array of |  | Columns by which to group the query. This field is deprecated, use `columns` instead. |
| `grouping_sets` | array of array of string |  | Rollup levels for non-additive totals: each entry is the list of groupby columns to group at that level (e.g. the empty list is the grand total). When set and the engine supports it, the levels are computed in a single GROUPING SETS query. |
| `having` | string |  | HAVING clause to be added to aggregate queries using AND operator. This field is deprecated and should be passed to `extras`. |
| `is_rowcount` | boolean |  | Should the rowcount of the actual query be returned |
| `is_timeseries` | boolean |  | Is the `query_object` a timeseries. |
| `metrics` | array of |  | Aggregate expressions. Metrics can be passed as both references to datasource metrics (strings), or ad-hoc metricswhich are defined only within the query object. See `ChartDataAdhocMetricSchema` for the structure of ad-hoc metrics. |
| `order_desc` | boolean |  | Reverse order. Default: `false` |
| `orderby` | array of |  | Expects a list of lists where the first element is the column name which to sort by, and the second element is a boolean. |
| `post_processing` | array of allOf(`ChartDataPostProcessingOperation`) |  | Post processing operations to be applied to the result set. Operations are applied to the result set in sequential order. |
| `result_type` | object enum: columns, full, query, results, samples, timegrains, post_processed, drill_detail, None |  |  |
| `row_limit` | integer |  | Maximum row count (0=disabled). Default: `config["ROW_LIMIT"]` |
| `row_offset` | integer |  | Number of rows to skip. Default: `0` |
| `series_columns` | array of |  | Columns to use when limiting series count. All columns must be present in the `columns` property. Requires `series_limit` and `series_limit_metric` to be set. |
| `series_limit` | integer |  | Maximum number of series. Requires `series` and `series_limit_metric` to be set. |
| `series_limit_metric` | object |  | Metric used to limit timeseries queries by. Requires `series` and `series_limit` to be set. |
| `time_compare_full_range` | boolean |  | When using a time comparison (time_offsets), plot each shifted series across its full time range instead of truncating it to the main series' range. Useful for comparing a partial current period against complete prior periods. |
| `time_offsets` | array of string |  |  |
| `time_range` | string |  | A time rage, either expressed as a colon separated string `since : until` or human readable freeform. Valid formats for `since` and `until` are: - ISO 8601 - X days/years/hours/day/year/weeks - X days/years/hours/day/year/weeks ago - X days/years/hours/day/year/weeks from now Additionally, the following freeform can be used: - Last day - Last week - Last month - Last quarter - Last year - No filter - Last X seconds/minutes/hours/days/weeks/months/years - Next X seconds/minutes/hours/days/weeks/months/years |
| `time_shift` | string |  | A human-readable date/time string. Please refer to [parsdatetime](https://github.com/bear/parsedatetime) documentation for details on valid values. |
| `timeseries_limit` | integer |  | Maximum row count for timeseries queries. This field is deprecated, use `series_limit` instead.Default: `0` |
| `timeseries_limit_metric` | object |  | Metric used to limit timeseries queries by. This field is deprecated, use `series_limit_metric` instead. |
| `url_params` | object |  | Optional query parameters passed to a dashboard or Explore view |
| `where` | string |  | WHERE clause to be added to queries using AND operator.This field is deprecated and should be passed to `extras`. |

## ChartDataQueryTiming

| Field | Type | Required | Description |
|---|---|---|---|
| `cache_resolution_ms` | number | yes |  |
| `data_acquisition_ms` | number | yes |  |
| `payload_assembly_ms` | number | yes |  |
| `query_planning_ms` | number | yes |  |
| `total_ms` | number | yes |  |

## ChartDataResponseResult

| Field | Type | Required | Description |
|---|---|---|---|
| `annotation_data` | array of object |  | All requested annotation data |
| `applied_filters` | array of object |  | A list with applied filters |
| `cache_key` | string | yes | Unique cache key for query object |
| `cache_timeout` | integer | yes | Cache timeout in following order: custom timeout, datasource timeout, cache default timeout, config default cache timeout. |
| `cached_dttm` | string | yes | Cache timestamp |
| `colnames` | array of string |  | A list of column names |
| `coltypes` | array of integer |  | A list of generic data types of each column |
| `data` | array of object |  | A list with results |
| `detected_currency` | string |  | Detected ISO 4217 currency code when AUTO mode is used. Returns the currency code if all filtered data contains a single currency or null if multiple currencies are present. |
| `error` | string |  | Error |
| `from_dttm` | integer |  | Start timestamp of time range |
| `is_cached` | boolean | yes | Is the result cached |
| `queried_dttm` | string | yes | UTC timestamp when the query was executed (ISO 8601 format) |
| `query` | string |  | The executed query statement. May be absent when validation errors occur. |
| `rejected_filters` | array of object |  | A list with rejected filters |
| `rowcount` | integer |  | Amount of rows in result set |
| `stacktrace` | string |  | Stacktrace if there was an error |
| `status` | string enum: stopped, failed, pending, running, scheduled, success, timed_out |  | Status of the query |
| `timing` | allOf(`ChartDataTiming`) |  | Optional versioned query lifecycle timing breakdown in milliseconds. Present only when CHART_DATA_INCLUDE_TIMING is enabled; disabled by default. |
| `to_dttm` | integer |  | End timestamp of time range |
| `warning` | string |  | Warning message when results were truncated |

## ChartDataResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `dashboard_filters` | allOf(`DashboardFiltersResponseSchema`) |  | Metadata about dashboard native filters applied to the query. Only present when filters_dashboard_id is provided. |
| `result` | array of `ChartDataResponseResult` |  | A list of results for each corresponding query in the request. |

## ChartDataRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## ChartDataRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `cache_timeout` | integer |  |  |
| `certification_details` | string |  |  |
| `certified_by` | string |  |  |
| `changed_by` | `ChartDataRestApi.get_list.User` |  |  |
| `changed_by_name` | object |  |  |
| `changed_on_delta_humanized` | object |  |  |
| `changed_on_dttm` | object |  |  |
| `changed_on_utc` | object |  |  |
| `created_by` | `ChartDataRestApi.get_list.User1` |  |  |
| `created_by_name` | object |  |  |
| `created_on_delta_humanized` | object |  |  |
| `dashboards` | array of `ChartDataRestApi.get_list.Dashboard` |  |  |
| `datasource_id` | integer |  |  |
| `datasource_name_text` | object |  |  |
| `datasource_type` | string |  |  |
| `datasource_url` | object |  |  |
| `description` | string |  |  |
| `description_markeddown` | object |  |  |
| `edit_url` | object |  |  |
| `editors` | array of `ChartDataRestApi.get_list.Subject` |  |  |
| `form_data` | object |  |  |
| `id` | integer |  |  |
| `is_managed_externally` | boolean |  |  |
| `last_saved_at` | string (date-time) |  |  |
| `last_saved_by` | `ChartDataRestApi.get_list.User2` |  |  |
| `params` | string |  |  |
| `slice_name` | string |  |  |
| `slice_url` | object |  |  |
| `table` | `ChartDataRestApi.get_list.SqlaTable` |  |  |
| `tags` | array of `ChartDataRestApi.get_list.Tag` |  |  |
| `thumbnail_url` | object |  |  |
| `url` | object |  |  |
| `uuid` | string (uuid) |  |  |
| `viewers` | array of `ChartDataRestApi.get_list.Subject1` |  |  |
| `viz_type` | string |  |  |

## ChartDataRestApi.get_list.Dashboard

| Field | Type | Required | Description |
|---|---|---|---|
| `dashboard_title` | string |  |  |
| `id` | integer |  |  |

## ChartDataRestApi.get_list.SqlaTable

| Field | Type | Required | Description |
|---|---|---|---|
| `default_endpoint` | string |  |  |
| `table_name` | string | yes |  |

## ChartDataRestApi.get_list.Subject

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | yes |  |
| `type` | integer | yes |  |

## ChartDataRestApi.get_list.Subject1

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | yes |  |
| `type` | integer | yes |  |

## ChartDataRestApi.get_list.Tag

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  |
| `type` | object enum: 1, 2, 3, 4 |  |  |

## ChartDataRestApi.get_list.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## ChartDataRestApi.get_list.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## ChartDataRestApi.get_list.User2

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## ChartDataRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for this chart. Note this defaults to the datasource/table timeout if undefined. |
| `certification_details` | string |  | Details of the certification |
| `certified_by` | string |  | Person or group that has certified this chart |
| `dashboards` | array of integer |  |  |
| `datasource_id` | integer | yes | The id of the dataset/datasource this new chart will use. A complete datasource identification needs `datasource_id` and `datasource_type`. |
| `datasource_name` | string |  | The datasource name. |
| `datasource_type` | string enum: table, dataset, query, saved_query, view, semantic_view | yes | The type of dataset/datasource identified on `datasource_id`. |
| `description` | string |  | A description of the chart propose. |
| `editors` | array of integer |  |  |
| `external_url` | string |  |  |
| `is_managed_externally` | boolean |  |  |
| `params` | string |  | Parameters are generated dynamically when clicking the save or overwrite button in the explore view. This JSON object for power users who may want to alter specific parameters. |
| `query_context` | string |  | The query context represents the queries that need to run in order to generate the data the visualization, and in what format the data should be returned. |
| `query_context_generation` | boolean |  | The query context generation represents whether the query_contextis user generated or not so that it does not update user modifiedstate. |
| `slice_name` | string | yes | The name of the chart. |
| `uuid` | string (uuid) |  |  |
| `viewers` | array of integer |  |  |
| `viz_type` | string |  | The type of chart visualization used. |

## ChartDataRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for this chart. Note this defaults to the datasource/table timeout if undefined. |
| `certification_details` | string |  | Details of the certification |
| `certified_by` | string |  | Person or group that has certified this chart |
| `dashboards` | array of integer |  |  |
| `datasource_id` | integer |  | The id of the dataset/datasource this new chart will use. A complete datasource identification needs `datasource_id` and `datasource_type`. |
| `datasource_type` | string enum: table, dataset, query, saved_query, view, semantic_view, None |  | The type of dataset/datasource identified on `datasource_id`. |
| `description` | string |  | A description of the chart propose. |
| `editors` | array of integer |  |  |
| `external_url` | string |  |  |
| `is_managed_externally` | boolean |  |  |
| `normalization_changes` | array of object |  | Optional advisory Explore hydration transitions used only to remove exact automatic normalization changes from human-readable version history. Invalid metadata is ignored. |
| `params` | string |  | Parameters are generated dynamically when clicking the save or overwrite button in the explore view. This JSON object for power users who may want to alter specific parameters. |
| `query_context` | string |  | The query context represents the queries that need to run in order to generate the data the visualization, and in what format the data should be returned. |
| `query_context_generation` | boolean |  | The query context generation represents whether the query_contextis user generated or not so that it does not update user modifiedstate. |
| `slice_name` | string |  | The name of the chart. |
| `tags` | array of integer |  |  |
| `uuid` | string (uuid) |  |  |
| `viewers` | array of integer |  |  |
| `viz_type` | string |  | The type of chart visualization used. |

## ChartDataRollingOptionsSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `center` | boolean |  | Should the label be at the center of the window.Default: `false` |
| `columns` | object | yes | columns on which to perform rolling, mapping source column to target column. For instance, `{'y': 'y'}` will replace the column `y` with the rolling value in `y`, while `{'y': 'y2'}` will add a column `y2` based on rolling values calculated from `y`, leaving the original column `y` unchanged. |
| `min_periods` | integer |  | The minimum amount of periods required for a row to be included in the result set. |
| `rolling_type` | string enum: average, argmin, argmax, cumsum, cumprod, max, mean, median, nansum, nanmin, nanmax, nanmean | yes | Type of rolling window. Any numpy function will work. |
| `rolling_type_options` | object |  | Optional options to pass to rolling method. Needed for e.g. quantile operation. |
| `win_type` | string enum: boxcar, triang, blackman, hamming, bartlett, parzen, bohman, blackmanharris, nuttall, barthann, kaiser, gaussian |  | Type of window function. See [SciPy window functions](https://docs.scipy.org/doc/scipy/reference /signal.windows.html#module-scipy.signal.windows) for more details. Some window functions require passing additional parameters to `rolling_type_options`. For instance, to use `gaussian`, the parameter `std` needs to be provided. |
| `window` | integer | yes | Size of the rolling window in days. |

## ChartDataSelectOptionsSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `columns` | array of string |  | Columns which to select from the input data, in the desired order. If columns are renamed, the original column name should be referenced here. |
| `exclude` | array of string |  | Columns to exclude from selection. |
| `rename` | array of object |  | columns which to rename, mapping source column to target column. For instance, `{'y': 'y2'}` will rename the column `y` to `y2`. |

## ChartDataSortOptionsSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `ascending` | object |  | Sort ascending (the default) or descending. A list of booleans may be given to set the direction per entry in `by`. |
| `by` | object |  | Name, or list of names, of the columns to sort by. Ignored when `is_sort_index` is set. |
| `is_sort_index` | boolean |  | Whether to sort by the index rather than by column values. |

## ChartDataTiming

| Field | Type | Required | Description |
|---|---|---|---|
| `query` | `ChartDataQueryTiming` | yes |  |
| `version` | integer enum: 1 | yes |  |

## ChartEntityResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for this chart. Note this defaults to the datasource/table timeout if undefined. |
| `certification_details` | string |  | Details of the certification |
| `certified_by` | string |  | Person or group that has certified this chart |
| `changed_on` | string (date-time) |  | The ISO date that the chart was last changed. |
| `description` | string |  | A description of the chart propose. |
| `description_markeddown` | string |  | Sanitized HTML version of the chart description. |
| `form_data` | object |  | Form data from the Explore controls used to form the chart's data query. |
| `id` | integer |  | The id of the chart. |
| `slice_name` | string |  | The name of the chart. |
| `slice_url` | string |  | The URL of the chart. |

## ChartFavStarResponseResult

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  | The Chart id |
| `value` | boolean |  | The FaveStar value |

## ChartGetDatasourceObjectDataResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `datasource_id` | integer |  | The datasource identifier |
| `datasource_type` | integer |  | The datasource type |

## ChartGetDatasourceObjectResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `label` | string |  | The name of the datasource |
| `value` | `ChartGetDatasourceObjectDataResponse` |  |  |

## ChartGetDatasourceResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `count` | integer |  | The total number of datasources |
| `result` | `ChartGetDatasourceObjectResponse` |  |  |

## ChartGetResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `cache_timeout` | string |  |  |
| `certification_details` | string |  |  |
| `certified_by` | string |  |  |
| `changed_on_delta_humanized` | string |  |  |
| `dashboards` | array of `Dashboard` |  |  |
| `datasource_id` | integer |  |  |
| `datasource_name_text` | object |  |  |
| `datasource_type` | string |  |  |
| `datasource_url` | object |  |  |
| `datasource_uuid` | string (uuid) |  |  |
| `description` | string |  |  |
| `editors` | array of `SubjectResponse` |  |  |
| `id` | integer |  | The id of the chart. |
| `is_managed_externally` | boolean |  |  |
| `params` | string |  |  |
| `query_context` | string |  |  |
| `slice_name` | string |  |  |
| `tags` | array of `Tag` |  |  |
| `thumbnail_url` | string |  |  |
| `url` | string |  |  |
| `uuid` | string (uuid) |  |  |
| `viewers` | array of `SubjectResponse` |  |  |
| `viz_type` | string |  |  |

## ChartRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## ChartRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `cache_timeout` | integer |  |  |
| `certification_details` | string |  |  |
| `certified_by` | string |  |  |
| `changed_by` | `ChartRestApi.get_list.User` |  |  |
| `changed_by_name` | object |  |  |
| `changed_on_delta_humanized` | object |  |  |
| `changed_on_dttm` | object |  |  |
| `changed_on_utc` | object |  |  |
| `created_by` | `ChartRestApi.get_list.User1` |  |  |
| `created_by_name` | object |  |  |
| `created_on_delta_humanized` | object |  |  |
| `dashboards` | array of `ChartRestApi.get_list.Dashboard` |  |  |
| `datasource_id` | integer |  |  |
| `datasource_name_text` | object |  |  |
| `datasource_type` | string |  |  |
| `datasource_url` | object |  |  |
| `description` | string |  |  |
| `description_markeddown` | object |  |  |
| `edit_url` | object |  |  |
| `editors` | array of `ChartRestApi.get_list.Subject` |  |  |
| `form_data` | object |  |  |
| `id` | integer |  |  |
| `is_managed_externally` | boolean |  |  |
| `last_saved_at` | string (date-time) |  |  |
| `last_saved_by` | `ChartRestApi.get_list.User2` |  |  |
| `params` | string |  |  |
| `slice_name` | string |  |  |
| `slice_url` | object |  |  |
| `table` | `ChartRestApi.get_list.SqlaTable` |  |  |
| `tags` | array of `ChartRestApi.get_list.Tag` |  |  |
| `thumbnail_url` | object |  |  |
| `url` | object |  |  |
| `uuid` | string (uuid) |  |  |
| `viewers` | array of `ChartRestApi.get_list.Subject1` |  |  |
| `viz_type` | string |  |  |

## ChartRestApi.get_list.Dashboard

| Field | Type | Required | Description |
|---|---|---|---|
| `dashboard_title` | string |  |  |
| `id` | integer |  |  |

## ChartRestApi.get_list.SqlaTable

| Field | Type | Required | Description |
|---|---|---|---|
| `default_endpoint` | string |  |  |
| `table_name` | string | yes |  |

## ChartRestApi.get_list.Subject

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | yes |  |
| `type` | integer | yes |  |

## ChartRestApi.get_list.Subject1

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | yes |  |
| `type` | integer | yes |  |

## ChartRestApi.get_list.Tag

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  |
| `type` | object enum: 1, 2, 3, 4 |  |  |

## ChartRestApi.get_list.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## ChartRestApi.get_list.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## ChartRestApi.get_list.User2

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## ChartRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for this chart. Note this defaults to the datasource/table timeout if undefined. |
| `certification_details` | string |  | Details of the certification |
| `certified_by` | string |  | Person or group that has certified this chart |
| `dashboards` | array of integer |  |  |
| `datasource_id` | integer | yes | The id of the dataset/datasource this new chart will use. A complete datasource identification needs `datasource_id` and `datasource_type`. |
| `datasource_name` | string |  | The datasource name. |
| `datasource_type` | string enum: table, dataset, query, saved_query, view, semantic_view | yes | The type of dataset/datasource identified on `datasource_id`. |
| `description` | string |  | A description of the chart propose. |
| `editors` | array of integer |  |  |
| `external_url` | string |  |  |
| `is_managed_externally` | boolean |  |  |
| `params` | string |  | Parameters are generated dynamically when clicking the save or overwrite button in the explore view. This JSON object for power users who may want to alter specific parameters. |
| `query_context` | string |  | The query context represents the queries that need to run in order to generate the data the visualization, and in what format the data should be returned. |
| `query_context_generation` | boolean |  | The query context generation represents whether the query_contextis user generated or not so that it does not update user modifiedstate. |
| `slice_name` | string | yes | The name of the chart. |
| `uuid` | string (uuid) |  |  |
| `viewers` | array of integer |  |  |
| `viz_type` | string |  | The type of chart visualization used. |

## ChartRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for this chart. Note this defaults to the datasource/table timeout if undefined. |
| `certification_details` | string |  | Details of the certification |
| `certified_by` | string |  | Person or group that has certified this chart |
| `dashboards` | array of integer |  |  |
| `datasource_id` | integer |  | The id of the dataset/datasource this new chart will use. A complete datasource identification needs `datasource_id` and `datasource_type`. |
| `datasource_type` | string enum: table, dataset, query, saved_query, view, semantic_view, None |  | The type of dataset/datasource identified on `datasource_id`. |
| `description` | string |  | A description of the chart propose. |
| `editors` | array of integer |  |  |
| `external_url` | string |  |  |
| `is_managed_externally` | boolean |  |  |
| `normalization_changes` | array of object |  | Optional advisory Explore hydration transitions used only to remove exact automatic normalization changes from human-readable version history. Invalid metadata is ignored. |
| `params` | string |  | Parameters are generated dynamically when clicking the save or overwrite button in the explore view. This JSON object for power users who may want to alter specific parameters. |
| `query_context` | string |  | The query context represents the queries that need to run in order to generate the data the visualization, and in what format the data should be returned. |
| `query_context_generation` | boolean |  | The query context generation represents whether the query_contextis user generated or not so that it does not update user modifiedstate. |
| `slice_name` | string |  | The name of the chart. |
| `tags` | array of integer |  |  |
| `uuid` | string (uuid) |  |  |
| `viewers` | array of integer |  |  |
| `viz_type` | string |  | The type of chart visualization used. |

## CssTemplateRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `changed_by` | `CssTemplateRestApi.get.User` |  |  |
| `changed_on_delta_humanized` | object |  |  |
| `created_by` | `CssTemplateRestApi.get.User1` |  |  |
| `css` | string |  |  |
| `id` | integer |  |  |
| `template_name` | string |  |  |

## CssTemplateRestApi.get.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## CssTemplateRestApi.get.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## CssTemplateRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `changed_by` | `CssTemplateRestApi.get_list.User` |  |  |
| `changed_on_delta_humanized` | object |  |  |
| `created_by` | `CssTemplateRestApi.get_list.User1` |  |  |
| `created_on` | string (date-time) |  |  |
| `css` | string |  |  |
| `id` | integer |  |  |
| `template_name` | string |  |  |

## CssTemplateRestApi.get_list.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## CssTemplateRestApi.get_list.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## CssTemplateRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `css` | string |  |  |
| `template_name` | string |  |  |

## CssTemplateRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `css` | string |  |  |
| `template_name` | string |  |  |

## CurrentUserPutSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `current_password` | string |  | The current user's existing password; required when the account has one |
| `first_name` | string |  | The current user's first name |
| `last_name` | string |  | The current user's last name |
| `password` | string |  | The current user's new password; requires current_password when the account already has one |

## Dashboard

| Field | Type | Required | Description |
|---|---|---|---|
| `dashboard_title` | string |  |  |
| `id` | integer |  |  |
| `json_metadata` | string |  |  |

## DashboardCacheScreenshotResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `cache_key` | string |  | The cache key |
| `dashboard_url` | string |  | The url to render the dashboard |
| `image_url` | string |  | The url to fetch the screenshot |
| `task_status` | string |  | The status of the async screenshot |
| `task_timeout_seconds` | integer |  | The client wait budget for the Pending and Computing task states |
| `task_updated_at` | string |  | The timestamp of the last change in status |

## DashboardChartCustomizationsConfigUpdateSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `deleted` | array of string |  |  |
| `modified` | array of |  |  |
| `reordered` | array of string |  |  |

## DashboardColorsConfigUpdateSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `color_namespace` | string |  |  |
| `color_scheme` | string |  |  |
| `color_scheme_domain` | array of string |  |  |
| `label_colors` | object |  |  |
| `map_label_colors` | object |  |  |
| `shared_label_colors` | array of string |  |  |

## DashboardCopySchema

| Field | Type | Required | Description |
|---|---|---|---|
| `css` | string |  | Override CSS for the dashboard. |
| `dashboard_title` | string |  | A title for the dashboard. |
| `duplicate_slices` | boolean |  | Whether or not to also copy all charts on the dashboard |
| `json_metadata` | string | yes | This JSON object is generated dynamically when clicking the save or overwrite button in the dashboard view. It is exposed here for reference and for power users who may want to alter specific parameters. |

## DashboardDatasetSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `always_filter_main_dttm` | boolean |  |  |
| `cache_timeout` | integer |  |  |
| `column_formats` | object |  |  |
| `column_names` | array of string |  |  |
| `column_types` | array of integer |  |  |
| `columns` | array of object |  |  |
| `currency_code_column` | string |  |  |
| `database` | `Database` |  |  |
| `datasource_name` | string |  |  |
| `default_endpoint` | string |  |  |
| `edit_url` | string |  |  |
| `editors` | array of `SubjectResponse` |  |  |
| `fetch_values_predicate` | string |  |  |
| `filter_select` | boolean |  |  |
| `filter_select_enabled` | boolean |  |  |
| `granularity_sqla` | array of array of string |  |  |
| `health_check_message` | string |  |  |
| `id` | integer |  |  |
| `is_sqllab_view` | boolean |  |  |
| `main_dttm_col` | string |  |  |
| `metrics` | array of object |  |  |
| `name` | string |  |  |
| `normalize_columns` | boolean |  |  |
| `offset` | integer |  |  |
| `order_by_choices` | array of array of string |  |  |
| `params` | string |  |  |
| `parent` | object |  |  |
| `perm` | string |  |  |
| `schema` | string |  |  |
| `select_star` | string |  |  |
| `sql` | string |  |  |
| `supports_drill_to_detail` | boolean |  |  |
| `supports_samples` | boolean |  |  |
| `table_name` | string |  |  |
| `template_params` | string |  |  |
| `time_grain_sqla` | array of array of string |  |  |
| `type` | string |  |  |
| `uid` | string |  |  |
| `verbose_map` | object |  |  |

## DashboardExportXlsxPostSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `active_data_mask` | object |  | Live dashboard filter state keyed by native filter id, each carrying an extraFormData object. |
| `mode` | string enum: data, images |  | Export mode: 'data' streams each chart's tabular result (default); 'images' embeds non-table charts as rendered images and keeps table charts tabular. |

## DashboardExportXlsxResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `job_id` | string |  | Correlation id for the async export task |

## DashboardFilterInfo

| Field | Type | Required | Description |
|---|---|---|---|
| `column` | string |  | Target column name for the filter |
| `id` | string | yes | The native filter ID |
| `name` | string | yes | The native filter name |
| `status` | string | yes | Filter status: 'applied' (default value was included in the query), 'not_applied' (filter had no default value and was omitted, matching dashboard initial-load behavior), or 'not_applied_uses_default_to_first_item_prequery' (filter uses defaultToFirstItem which requires a pre-query to resolve and cannot be applied server-side) |

## DashboardFiltersResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `filters` | array of `DashboardFilterInfo` |  | Metadata about each in-scope dashboard native filter and whether its default value was applied to the query |

## DashboardGetResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `certification_details` | string |  | Details of the certification |
| `certified_by` | string |  | Person or group that has certified this dashboard |
| `changed_by` | `User` |  |  |
| `changed_by_name` | string |  |  |
| `changed_on` | string (date-time) |  |  |
| `changed_on_delta_humanized` | string |  |  |
| `charts` | array of string |  |  |
| `created_by` | `User` |  |  |
| `created_on_delta_humanized` | string |  |  |
| `css` | string |  | Override CSS for the dashboard. |
| `custom_tags` | array of `Tag1` |  |  |
| `dashboard_title` | string |  | A title for the dashboard. |
| `description` | string |  |  |
| `editors` | array of `SubjectResponse` |  |  |
| `id` | integer |  |  |
| `is_managed_externally` | boolean |  |  |
| `json_metadata` | string |  | This JSON object is generated dynamically when clicking the save or overwrite button in the dashboard view. It is exposed here for reference and for power users who may want to alter specific parameters. |
| `position_json` | string |  | This json object describes the positioning of the widgets in the dashboard. It is dynamically generated when adjusting the widgets size and positions by using drag & drop in the dashboard view |
| `published` | boolean |  |  |
| `slug` | string |  |  |
| `tags` | array of `Tag1` |  |  |
| `theme` | allOf(`Theme`) |  |  |
| `thumbnail_url` | string |  |  |
| `url` | string |  |  |
| `uuid` | string (uuid) |  |  |
| `viewers` | array of `SubjectResponse` |  |  |

## DashboardNativeFiltersConfigUpdateSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `deleted` | array of string |  |  |
| `modified` | array of |  |  |
| `reordered` | array of string |  |  |

## DashboardPermalinkStateSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `activeTabs` | array of string |  | Current active dashboard tabs |
| `anchor` | string |  | Optional anchor link added to url hash |
| `chartStates` | object |  | Chart-level state for stateful tables (column order, sorting, filtering) |
| `dataMask` | object |  | Data mask used for native filter state |
| `urlParams` | array of object |  | URL Parameters |

## DashboardRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## DashboardRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `certification_details` | string |  |  |
| `certified_by` | string |  |  |
| `changed_by` | `DashboardRestApi.get_list.User` |  |  |
| `changed_by_name` | object |  |  |
| `changed_on_delta_humanized` | object |  |  |
| `changed_on_utc` | object |  |  |
| `created_by` | `DashboardRestApi.get_list.User1` |  |  |
| `created_on_delta_humanized` | object |  |  |
| `dashboard_title` | string |  |  |
| `description` | string |  |  |
| `editors` | array of `DashboardRestApi.get_list.Subject` |  |  |
| `id` | integer |  |  |
| `is_managed_externally` | boolean |  |  |
| `published` | boolean |  |  |
| `slug` | string |  |  |
| `status` | object |  |  |
| `tags` | array of `DashboardRestApi.get_list.Tag` |  |  |
| `url` | object |  |  |
| `uuid` | string (uuid) |  |  |
| `viewers` | array of `DashboardRestApi.get_list.Subject1` |  |  |

## DashboardRestApi.get_list.Subject

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | yes |  |
| `type` | integer | yes |  |

## DashboardRestApi.get_list.Subject1

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | yes |  |
| `type` | integer | yes |  |

## DashboardRestApi.get_list.Tag

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  |
| `type` | object enum: 1, 2, 3, 4 |  |  |

## DashboardRestApi.get_list.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## DashboardRestApi.get_list.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## DashboardRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `certification_details` | string |  | Details of the certification |
| `certified_by` | string |  | Person or group that has certified this dashboard |
| `css` | string |  | Override CSS for the dashboard. |
| `dashboard_title` | string |  | A title for the dashboard. |
| `description` | string |  | A description for the dashboard. |
| `editors` | array of integer |  |  |
| `external_url` | string |  |  |
| `is_managed_externally` | boolean |  |  |
| `json_metadata` | string |  | This JSON object is generated dynamically when clicking the save or overwrite button in the dashboard view. It is exposed here for reference and for power users who may want to alter specific parameters. |
| `position_json` | string |  | This json object describes the positioning of the widgets in the dashboard. It is dynamically generated when adjusting the widgets size and positions by using drag & drop in the dashboard view |
| `published` | boolean |  | Determines whether or not this dashboard is visible in the list of all dashboards. |
| `slug` | string |  | Unique identifying part for the web address of the dashboard. |
| `theme_id` | integer |  | Theme ID for the dashboard |
| `uuid` | string (uuid) |  |  |
| `viewers` | array of integer |  |  |

## DashboardRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `certification_details` | string |  | Details of the certification |
| `certified_by` | string |  | Person or group that has certified this dashboard |
| `css` | string |  | Override CSS for the dashboard. |
| `dashboard_title` | string |  | A title for the dashboard. |
| `description` | string |  | A description for the dashboard. |
| `editors` | array of integer |  |  |
| `external_url` | string |  |  |
| `is_managed_externally` | boolean |  |  |
| `json_metadata` | string |  | This JSON object is generated dynamically when clicking the save or overwrite button in the dashboard view. It is exposed here for reference and for power users who may want to alter specific parameters. |
| `position_json` | string |  | This json object describes the positioning of the widgets in the dashboard. It is dynamically generated when adjusting the widgets size and positions by using drag & drop in the dashboard view |
| `published` | boolean |  | Determines whether or not this dashboard is visible in the list of all dashboards. |
| `slug` | string |  | Unique identifying part for the web address of the dashboard. |
| `tags` | array of integer |  |  |
| `theme_id` | integer |  | Theme ID for the dashboard |
| `uuid` | string (uuid) |  |  |
| `viewers` | array of integer |  |  |

## DashboardScreenshotPostSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `activeTabs` | array of string |  | A list representing active tabs. |
| `anchor` | string |  | A string representing the anchor. |
| `dataMask` | object |  | An object representing the data mask. |
| `urlParams` | array of |  | A list of tuples, each containing two strings. |

## Database

| Field | Type | Required | Description |
|---|---|---|---|
| `allow_multi_catalog` | boolean |  |  |
| `allows_cost_estimate` | boolean |  |  |
| `allows_subquery` | boolean |  |  |
| `allows_virtual_table_explore` | boolean |  |  |
| `backend` | string |  |  |
| `disable_data_preview` | boolean |  |  |
| `disable_drill_to_detail` | boolean |  |  |
| `explore_database_id` | integer |  |  |
| `id` | integer |  |  |
| `name` | string |  |  |

## Database1

| Field | Type | Required | Description |
|---|---|---|---|
| `database_name` | string |  |  |

## DatabaseConnectionSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `allow_ctas` | boolean |  | Allow CREATE TABLE AS option in SQL Lab |
| `allow_cvas` | boolean |  | Allow CREATE VIEW AS option in SQL Lab |
| `allow_dml` | boolean |  | Allow users to run non-SELECT statements (UPDATE, DELETE, CREATE, ...) in SQL Lab |
| `allow_file_upload` | boolean |  | Allow to upload CSV file data into this databaseIf selected, please set the schemas allowed for csv upload in Extra. |
| `allow_run_async` | boolean |  | Operate the database in asynchronous mode, meaning that the queries are executed on remote workers as opposed to on the web server itself. This assumes that you have a Celery worker setup as well as a results backend. Refer to the installation docs for more information. |
| `backend` | string |  | SQLAlchemy engine to use |
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for charts of this database. A timeout of 0 indicates that the cache never expires, and -1 bypasses the cache. Note this defaults to the global timeout if undefined. |
| `configuration_method` | string |  | Configuration_method is used on the frontend to inform the backend whether to explode parameters or to provide only a sqlalchemy_uri. |
| `database_name` | string |  | A database name to identify this connection. |
| `driver` | string |  | SQLAlchemy driver to use |
| `engine_information` | `EngineInformation` |  |  |
| `expose_in_sqllab` | boolean |  | Expose this database to SQLLab |
| `extra` | string |  | <p>JSON string containing extra configuration elements.<br>1. The <code>engine_params</code> object gets unpacked into the <a href="https://docs.sqlalchemy.org/en/latest/core/engines.html#sqlalchemy.create_engine" rel="noopener noreferrer">sqlalchemy.create_engine</a> call, while the <code>metadata_params</code> gets unpacked into the <a href="https://docs.sqlalchemy.org/en/rel_1_0/core/metadata.html#sqlalchemy.schema.MetaData" rel="noopener noreferrer">sqlalchemy.MetaData</a> call.<br>2. The <code>metadata_cache_timeout</code> is a cache timeout setting in seconds for metadata fetch of this database. Specify it as <strong>"metadata_cache_timeout": {"schema_cache_timeout": 600, "table_cache_timeout": 600}</strong>. If unset, cache will not be enabled for the functionality. A timeout of 0 indicates that the cache never expires.<br>3. The <code>schemas_allowed_for_file_upload</code> is a comma separated list of schemas that CSVs are allowed to upload to. Specify it as <strong>"schemas_allowed_for_file_upload": ["public", "csv_upload"]</strong>. If database flavor does not support schema or any schema is allowed to be accessed, just leave the list empty<br>4. The <code>version</code> field is a string specifying the this db's version. This should be used with Presto DBs so that the syntax is correct<br>5. The <code>allows_virtual_table_explore</code> field is a boolean specifying whether or not the Explore button in SQL Lab results is shown.<br>6. The <code>disable_data_preview</code> field is a boolean specifying whether or not data preview queries will be run when fetching table metadata in SQL Lab.<br>7. The <code>disable_drill_to_detail</code> field is a boolean specifying whether or not drill to detail is disabled for the database.<br>8. The <code>allow_multi_catalog</code> indicates if the database allows changing the default catalog when running queries and creating datasets.<br>9. The <code>disable_sampling_read_limit_override</code> field is a boolean specifying whether system-generated sampling queries (filter values, samples/preview, datetime format detection) that an engine rejects with a read-limit error should fail outright instead of being retried once with the engine's bounded-read override. Only affects engines that implement such an override.</p> |
| `force_ctas_schema` | string |  | When allowing CREATE TABLE AS option in SQL Lab, this option forces the table to be created in this schema |
| `id` | integer |  | Database ID (for updates) |
| `impersonate_user` | boolean |  | If Presto, all the queries in SQL Lab are going to be executed as the currently logged on user who must have permission to run them.<br/>If Hive and hive.server2.enable.doAs is enabled, will run the queries as service account, but impersonate the currently logged on user via hive.server2.proxy.user property. |
| `is_managed_externally` | boolean |  |  |
| `masked_encrypted_extra` | string |  | <p>JSON string containing additional connection configuration.<br>This is used to provide connection information for systems like Hive, Presto, and BigQuery, which do not conform to the username:password syntax normally used by SQLAlchemy.</p> |
| `parameters` | object |  | DB-specific parameters for configuration |
| `parameters_schema` | object |  | JSONSchema for configuring the database by parameters instead of SQLAlchemy URI |
| `server_cert` | string |  | <p>Optional CA_BUNDLE contents to validate HTTPS requests. Only available on certain database engines.</p> |
| `sqlalchemy_uri` | string |  | <p>Refer to the <a href="https://docs.sqlalchemy.org/en/rel_1_2/core/engines.html#database-urls" rel="noopener noreferrer">SqlAlchemy docs</a> for more information on how to structure your URI.</p> |
| `ssh_tunnel` | allOf(`DatabaseSSHTunnel`) |  |  |
| `uuid` | string |  |  |

## DatabaseFunctionNamesResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `function_names` | array of string |  |  |

## DatabaseRelatedChart

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `slice_name` | string |  |  |
| `viz_type` | string |  |  |

## DatabaseRelatedCharts

| Field | Type | Required | Description |
|---|---|---|---|
| `count` | integer |  | Chart count |
| `result` | array of `DatabaseRelatedChart` |  | A list of dashboards |

## DatabaseRelatedDashboard

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `json_metadata` | object |  |  |
| `slug` | string |  |  |
| `title` | string |  |  |

## DatabaseRelatedDashboards

| Field | Type | Required | Description |
|---|---|---|---|
| `count` | integer |  | Dashboard count |
| `result` | array of `DatabaseRelatedDashboard` |  | A list of dashboards |

## DatabaseRelatedDataset

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `schema` | string |  |  |
| `table_name` | string |  |  |

## DatabaseRelatedDatasets

| Field | Type | Required | Description |
|---|---|---|---|
| `count` | integer |  | Dataset count |
| `result` | array of `DatabaseRelatedDataset` |  | A list of datasets |

## DatabaseRelatedObjectsResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `charts` | `DatabaseRelatedCharts` |  |  |
| `dashboards` | `DatabaseRelatedDashboards` |  |  |
| `datasets` | `DatabaseRelatedDatasets` |  |  |

## DatabaseRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `allow_ctas` | boolean |  |  |
| `allow_cvas` | boolean |  |  |
| `allow_dml` | boolean |  |  |
| `allow_file_upload` | boolean |  |  |
| `allow_run_async` | boolean |  |  |
| `backend` | object |  |  |
| `cache_timeout` | integer |  |  |
| `configuration_method` | string |  |  |
| `database_name` | string | yes |  |
| `driver` | object |  |  |
| `engine_information` | object |  |  |
| `expose_in_sqllab` | boolean |  |  |
| `force_ctas_schema` | string |  |  |
| `id` | integer |  |  |
| `impersonate_user` | boolean |  |  |
| `is_managed_externally` | boolean |  |  |
| `uuid` | string (uuid) |  |  |

## DatabaseRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `allow_ctas` | boolean |  |  |
| `allow_cvas` | boolean |  |  |
| `allow_dml` | boolean |  |  |
| `allow_file_upload` | boolean |  |  |
| `allow_multi_catalog` | object |  |  |
| `allow_run_async` | boolean |  |  |
| `allows_cost_estimate` | object |  |  |
| `allows_subquery` | object |  |  |
| `allows_virtual_table_explore` | object |  |  |
| `backend` | object |  |  |
| `changed_by` | `DatabaseRestApi.get_list.User` |  |  |
| `changed_on` | string (date-time) |  |  |
| `changed_on_delta_humanized` | object |  |  |
| `configuration_method` | string |  |  |
| `created_by` | `DatabaseRestApi.get_list.User1` |  |  |
| `database_name` | string | yes |  |
| `disable_data_preview` | object |  |  |
| `disable_drill_to_detail` | object |  |  |
| `engine_information` | object |  |  |
| `explore_database_id` | object |  |  |
| `expose_in_sqllab` | boolean |  |  |
| `extra` | string |  |  |
| `force_ctas_schema` | string |  |  |
| `id` | integer |  |  |
| `uuid` | string (uuid) |  |  |

## DatabaseRestApi.get_list.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `last_name` | string | yes |  |

## DatabaseRestApi.get_list.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `last_name` | string | yes |  |

## DatabaseRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `allow_ctas` | boolean |  | Allow CREATE TABLE AS option in SQL Lab |
| `allow_cvas` | boolean |  | Allow CREATE VIEW AS option in SQL Lab |
| `allow_dml` | boolean |  | Allow users to run non-SELECT statements (UPDATE, DELETE, CREATE, ...) in SQL Lab |
| `allow_file_upload` | boolean |  | Allow to upload CSV file data into this databaseIf selected, please set the schemas allowed for csv upload in Extra. |
| `allow_run_async` | boolean |  | Operate the database in asynchronous mode, meaning that the queries are executed on remote workers as opposed to on the web server itself. This assumes that you have a Celery worker setup as well as a results backend. Refer to the installation docs for more information. |
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for charts of this database. A timeout of 0 indicates that the cache never expires, and -1 bypasses the cache. Note this defaults to the global timeout if undefined. |
| `configuration_method` | object enum: sqlalchemy_form, dynamic_form |  | Configuration_method is used on the frontend to inform the backend whether to explode parameters or to provide only a sqlalchemy_uri. |
| `database_name` | string | yes | A database name to identify this connection. |
| `driver` | string |  | SQLAlchemy driver to use |
| `engine` | string |  | SQLAlchemy engine to use |
| `expose_in_sqllab` | boolean |  | Expose this database to SQLLab |
| `external_url` | string |  |  |
| `extra` | string |  | <p>JSON string containing extra configuration elements.<br>1. The <code>engine_params</code> object gets unpacked into the <a href="https://docs.sqlalchemy.org/en/latest/core/engines.html#sqlalchemy.create_engine" rel="noopener noreferrer">sqlalchemy.create_engine</a> call, while the <code>metadata_params</code> gets unpacked into the <a href="https://docs.sqlalchemy.org/en/rel_1_0/core/metadata.html#sqlalchemy.schema.MetaData" rel="noopener noreferrer">sqlalchemy.MetaData</a> call.<br>2. The <code>metadata_cache_timeout</code> is a cache timeout setting in seconds for metadata fetch of this database. Specify it as <strong>"metadata_cache_timeout": {"schema_cache_timeout": 600, "table_cache_timeout": 600}</strong>. If unset, cache will not be enabled for the functionality. A timeout of 0 indicates that the cache never expires.<br>3. The <code>schemas_allowed_for_file_upload</code> is a comma separated list of schemas that CSVs are allowed to upload to. Specify it as <strong>"schemas_allowed_for_file_upload": ["public", "csv_upload"]</strong>. If database flavor does not support schema or any schema is allowed to be accessed, just leave the list empty<br>4. The <code>version</code> field is a string specifying the this db's version. This should be used with Presto DBs so that the syntax is correct<br>5. The <code>allows_virtual_table_explore</code> field is a boolean specifying whether or not the Explore button in SQL Lab results is shown.<br>6. The <code>disable_data_preview</code> field is a boolean specifying whether or not data preview queries will be run when fetching table metadata in SQL Lab.<br>7. The <code>disable_drill_to_detail</code> field is a boolean specifying whether or not drill to detail is disabled for the database.<br>8. The <code>allow_multi_catalog</code> indicates if the database allows changing the default catalog when running queries and creating datasets.<br>9. The <code>disable_sampling_read_limit_override</code> field is a boolean specifying whether system-generated sampling queries (filter values, samples/preview, datetime format detection) that an engine rejects with a read-limit error should fail outright instead of being retried once with the engine's bounded-read override. Only affects engines that implement such an override.</p> |
| `force_ctas_schema` | string |  | When allowing CREATE TABLE AS option in SQL Lab, this option forces the table to be created in this schema |
| `impersonate_user` | boolean |  | If Presto, all the queries in SQL Lab are going to be executed as the currently logged on user who must have permission to run them.<br/>If Hive and hive.server2.enable.doAs is enabled, will run the queries as service account, but impersonate the currently logged on user via hive.server2.proxy.user property. |
| `is_managed_externally` | boolean |  |  |
| `masked_encrypted_extra` | string |  | <p>JSON string containing additional connection configuration.<br>This is used to provide connection information for systems like Hive, Presto, and BigQuery, which do not conform to the username:password syntax normally used by SQLAlchemy.</p> |
| `parameters` | object |  | DB-specific parameters for configuration |
| `server_cert` | string |  | <p>Optional CA_BUNDLE contents to validate HTTPS requests. Only available on certain database engines.</p> |
| `sqlalchemy_uri` | string |  | <p>Refer to the <a href="https://docs.sqlalchemy.org/en/rel_1_2/core/engines.html#database-urls" rel="noopener noreferrer">SqlAlchemy docs</a> for more information on how to structure your URI.</p> |
| `ssh_tunnel` | allOf(`DatabaseSSHTunnel`) |  |  |
| `uuid` | string |  |  |

## DatabaseRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `allow_ctas` | boolean |  | Allow CREATE TABLE AS option in SQL Lab |
| `allow_cvas` | boolean |  | Allow CREATE VIEW AS option in SQL Lab |
| `allow_dml` | boolean |  | Allow users to run non-SELECT statements (UPDATE, DELETE, CREATE, ...) in SQL Lab |
| `allow_file_upload` | boolean |  | Allow to upload CSV file data into this databaseIf selected, please set the schemas allowed for csv upload in Extra. |
| `allow_run_async` | boolean |  | Operate the database in asynchronous mode, meaning that the queries are executed on remote workers as opposed to on the web server itself. This assumes that you have a Celery worker setup as well as a results backend. Refer to the installation docs for more information. |
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for charts of this database. A timeout of 0 indicates that the cache never expires, and -1 bypasses the cache. Note this defaults to the global timeout if undefined. |
| `configuration_method` | object enum: sqlalchemy_form, dynamic_form |  | Configuration_method is used on the frontend to inform the backend whether to explode parameters or to provide only a sqlalchemy_uri. |
| `database_name` | string |  | A database name to identify this connection. |
| `driver` | string |  | SQLAlchemy driver to use |
| `engine` | string |  | SQLAlchemy engine to use |
| `expose_in_sqllab` | boolean |  | Expose this database to SQLLab |
| `external_url` | string |  |  |
| `extra` | string |  | <p>JSON string containing extra configuration elements.<br>1. The <code>engine_params</code> object gets unpacked into the <a href="https://docs.sqlalchemy.org/en/latest/core/engines.html#sqlalchemy.create_engine" rel="noopener noreferrer">sqlalchemy.create_engine</a> call, while the <code>metadata_params</code> gets unpacked into the <a href="https://docs.sqlalchemy.org/en/rel_1_0/core/metadata.html#sqlalchemy.schema.MetaData" rel="noopener noreferrer">sqlalchemy.MetaData</a> call.<br>2. The <code>metadata_cache_timeout</code> is a cache timeout setting in seconds for metadata fetch of this database. Specify it as <strong>"metadata_cache_timeout": {"schema_cache_timeout": 600, "table_cache_timeout": 600}</strong>. If unset, cache will not be enabled for the functionality. A timeout of 0 indicates that the cache never expires.<br>3. The <code>schemas_allowed_for_file_upload</code> is a comma separated list of schemas that CSVs are allowed to upload to. Specify it as <strong>"schemas_allowed_for_file_upload": ["public", "csv_upload"]</strong>. If database flavor does not support schema or any schema is allowed to be accessed, just leave the list empty<br>4. The <code>version</code> field is a string specifying the this db's version. This should be used with Presto DBs so that the syntax is correct<br>5. The <code>allows_virtual_table_explore</code> field is a boolean specifying whether or not the Explore button in SQL Lab results is shown.<br>6. The <code>disable_data_preview</code> field is a boolean specifying whether or not data preview queries will be run when fetching table metadata in SQL Lab.<br>7. The <code>disable_drill_to_detail</code> field is a boolean specifying whether or not drill to detail is disabled for the database.<br>8. The <code>allow_multi_catalog</code> indicates if the database allows changing the default catalog when running queries and creating datasets.<br>9. The <code>disable_sampling_read_limit_override</code> field is a boolean specifying whether system-generated sampling queries (filter values, samples/preview, datetime format detection) that an engine rejects with a read-limit error should fail outright instead of being retried once with the engine's bounded-read override. Only affects engines that implement such an override.</p> |
| `force_ctas_schema` | string |  | When allowing CREATE TABLE AS option in SQL Lab, this option forces the table to be created in this schema |
| `impersonate_user` | boolean |  | If Presto, all the queries in SQL Lab are going to be executed as the currently logged on user who must have permission to run them.<br/>If Hive and hive.server2.enable.doAs is enabled, will run the queries as service account, but impersonate the currently logged on user via hive.server2.proxy.user property. |
| `is_managed_externally` | boolean |  |  |
| `masked_encrypted_extra` | string |  | <p>JSON string containing additional connection configuration.<br>This is used to provide connection information for systems like Hive, Presto, and BigQuery, which do not conform to the username:password syntax normally used by SQLAlchemy.</p> |
| `parameters` | object |  | DB-specific parameters for configuration |
| `server_cert` | string |  | <p>Optional CA_BUNDLE contents to validate HTTPS requests. Only available on certain database engines.</p> |
| `sqlalchemy_uri` | string |  | <p>Refer to the <a href="https://docs.sqlalchemy.org/en/rel_1_2/core/engines.html#database-urls" rel="noopener noreferrer">SqlAlchemy docs</a> for more information on how to structure your URI.</p> |
| `ssh_tunnel` | allOf(`DatabaseSSHTunnel`) |  |  |
| `uuid` | string |  |  |

## DatabaseSSHTunnel

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  | SSH Tunnel ID (for updates) |
| `password` | string |  |  |
| `private_key` | string |  |  |
| `private_key_password` | string |  |  |
| `server_address` | string |  |  |
| `server_host_key` | string |  | Expected SSH server host key in authorized-key form (e.g. 'ssh-ed25519 AAAA...'). When set, the server's host key is verified against it before the tunnel is opened. |
| `server_port` | integer |  |  |
| `username` | string |  |  |

## DatabaseSSHTunnelValidation

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  | SSH Tunnel ID (for updates) |
| `password` | string |  |  |
| `private_key` | string |  |  |
| `private_key_password` | string |  |  |
| `server_address` | string |  |  |
| `server_host_key` | string |  |  |
| `server_port` | integer |  |  |
| `username` | string |  |  |

## DatabaseSchemaAccessForFileUploadResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `schemas` | array of string |  | The list of schemas allowed for the database to upload information |

## DatabaseTablesResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `extra` | object |  | Extra data used to specify column metadata |
| `type` | string |  | table or view |
| `value` | string |  | The table or view name |

## DatabaseTestConnectionSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `configuration_method` | object enum: sqlalchemy_form, dynamic_form |  | Configuration_method is used on the frontend to inform the backend whether to explode parameters or to provide only a sqlalchemy_uri. |
| `database_name` | string |  | A database name to identify this connection. |
| `driver` | string |  | SQLAlchemy driver to use |
| `engine` | string |  | SQLAlchemy engine to use |
| `extra` | string |  | <p>JSON string containing extra configuration elements.<br>1. The <code>engine_params</code> object gets unpacked into the <a href="https://docs.sqlalchemy.org/en/latest/core/engines.html#sqlalchemy.create_engine" rel="noopener noreferrer">sqlalchemy.create_engine</a> call, while the <code>metadata_params</code> gets unpacked into the <a href="https://docs.sqlalchemy.org/en/rel_1_0/core/metadata.html#sqlalchemy.schema.MetaData" rel="noopener noreferrer">sqlalchemy.MetaData</a> call.<br>2. The <code>metadata_cache_timeout</code> is a cache timeout setting in seconds for metadata fetch of this database. Specify it as <strong>"metadata_cache_timeout": {"schema_cache_timeout": 600, "table_cache_timeout": 600}</strong>. If unset, cache will not be enabled for the functionality. A timeout of 0 indicates that the cache never expires.<br>3. The <code>schemas_allowed_for_file_upload</code> is a comma separated list of schemas that CSVs are allowed to upload to. Specify it as <strong>"schemas_allowed_for_file_upload": ["public", "csv_upload"]</strong>. If database flavor does not support schema or any schema is allowed to be accessed, just leave the list empty<br>4. The <code>version</code> field is a string specifying the this db's version. This should be used with Presto DBs so that the syntax is correct<br>5. The <code>allows_virtual_table_explore</code> field is a boolean specifying whether or not the Explore button in SQL Lab results is shown.<br>6. The <code>disable_data_preview</code> field is a boolean specifying whether or not data preview queries will be run when fetching table metadata in SQL Lab.<br>7. The <code>disable_drill_to_detail</code> field is a boolean specifying whether or not drill to detail is disabled for the database.<br>8. The <code>allow_multi_catalog</code> indicates if the database allows changing the default catalog when running queries and creating datasets.<br>9. The <code>disable_sampling_read_limit_override</code> field is a boolean specifying whether system-generated sampling queries (filter values, samples/preview, datetime format detection) that an engine rejects with a read-limit error should fail outright instead of being retried once with the engine's bounded-read override. Only affects engines that implement such an override.</p> |
| `impersonate_user` | boolean |  | If Presto, all the queries in SQL Lab are going to be executed as the currently logged on user who must have permission to run them.<br/>If Hive and hive.server2.enable.doAs is enabled, will run the queries as service account, but impersonate the currently logged on user via hive.server2.proxy.user property. |
| `masked_encrypted_extra` | string |  | <p>JSON string containing additional connection configuration.<br>This is used to provide connection information for systems like Hive, Presto, and BigQuery, which do not conform to the username:password syntax normally used by SQLAlchemy.</p> |
| `parameters` | object |  | DB-specific parameters for configuration |
| `server_cert` | string |  | <p>Optional CA_BUNDLE contents to validate HTTPS requests. Only available on certain database engines.</p> |
| `sqlalchemy_uri` | string |  | <p>Refer to the <a href="https://docs.sqlalchemy.org/en/rel_1_2/core/engines.html#database-urls" rel="noopener noreferrer">SqlAlchemy docs</a> for more information on how to structure your URI.</p> |
| `ssh_tunnel` | allOf(`DatabaseSSHTunnel`) |  |  |

## DatabaseValidateParametersSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `catalog` | object |  | Gsheets specific column for managing label to sheet urls |
| `configuration_method` | object enum: sqlalchemy_form, dynamic_form | yes | Configuration_method is used on the frontend to inform the backend whether to explode parameters or to provide only a sqlalchemy_uri. |
| `database_name` | string |  | A database name to identify this connection. |
| `driver` | string |  | SQLAlchemy driver to use |
| `engine` | string | yes | SQLAlchemy engine to use |
| `extra` | string |  | <p>JSON string containing extra configuration elements.<br>1. The <code>engine_params</code> object gets unpacked into the <a href="https://docs.sqlalchemy.org/en/latest/core/engines.html#sqlalchemy.create_engine" rel="noopener noreferrer">sqlalchemy.create_engine</a> call, while the <code>metadata_params</code> gets unpacked into the <a href="https://docs.sqlalchemy.org/en/rel_1_0/core/metadata.html#sqlalchemy.schema.MetaData" rel="noopener noreferrer">sqlalchemy.MetaData</a> call.<br>2. The <code>metadata_cache_timeout</code> is a cache timeout setting in seconds for metadata fetch of this database. Specify it as <strong>"metadata_cache_timeout": {"schema_cache_timeout": 600, "table_cache_timeout": 600}</strong>. If unset, cache will not be enabled for the functionality. A timeout of 0 indicates that the cache never expires.<br>3. The <code>schemas_allowed_for_file_upload</code> is a comma separated list of schemas that CSVs are allowed to upload to. Specify it as <strong>"schemas_allowed_for_file_upload": ["public", "csv_upload"]</strong>. If database flavor does not support schema or any schema is allowed to be accessed, just leave the list empty<br>4. The <code>version</code> field is a string specifying the this db's version. This should be used with Presto DBs so that the syntax is correct<br>5. The <code>allows_virtual_table_explore</code> field is a boolean specifying whether or not the Explore button in SQL Lab results is shown.<br>6. The <code>disable_data_preview</code> field is a boolean specifying whether or not data preview queries will be run when fetching table metadata in SQL Lab.<br>7. The <code>disable_drill_to_detail</code> field is a boolean specifying whether or not drill to detail is disabled for the database.<br>8. The <code>allow_multi_catalog</code> indicates if the database allows changing the default catalog when running queries and creating datasets.<br>9. The <code>disable_sampling_read_limit_override</code> field is a boolean specifying whether system-generated sampling queries (filter values, samples/preview, datetime format detection) that an engine rejects with a read-limit error should fail outright instead of being retried once with the engine's bounded-read override. Only affects engines that implement such an override.</p> |
| `id` | integer |  | Database ID (for updates) |
| `impersonate_user` | boolean |  | If Presto, all the queries in SQL Lab are going to be executed as the currently logged on user who must have permission to run them.<br/>If Hive and hive.server2.enable.doAs is enabled, will run the queries as service account, but impersonate the currently logged on user via hive.server2.proxy.user property. |
| `masked_encrypted_extra` | string |  | <p>JSON string containing additional connection configuration.<br>This is used to provide connection information for systems like Hive, Presto, and BigQuery, which do not conform to the username:password syntax normally used by SQLAlchemy.</p> |
| `parameters` | object |  | DB-specific parameters for configuration |
| `server_cert` | string |  | <p>Optional CA_BUNDLE contents to validate HTTPS requests. Only available on certain database engines.</p> |
| `ssh_tunnel` | allOf(`DatabaseSSHTunnelValidation`) |  |  |

## Dataset

| Field | Type | Required | Description |
|---|---|---|---|
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for this dataset. |
| `column_formats` | object |  | Column formats. |
| `columns` | array of object |  | Columns metadata. |
| `database` | object |  | Database associated with the dataset. |
| `datasource_name` | string |  | Dataset name. |
| `default_endpoint` | string |  | Default endpoint for the dataset. |
| `description` | string |  | Dataset description. |
| `edit_url` | string |  | The URL for editing the dataset. |
| `editors` | array of `SubjectResponse` |  | List of editors |
| `extra` | object |  | JSON string containing extra configuration elements. |
| `fetch_values_predicate` | string |  | Predicate used when fetching values from the dataset. |
| `filter_select` | boolean |  | SELECT filter applied to the dataset. |
| `filter_select_enabled` | boolean |  | If the SELECT filter is enabled. |
| `granularity_sqla` | array of array of object |  | Name of temporal column used for time filtering for SQL datasources. This field is deprecated, use `granularity` instead. |
| `health_check_message` | string |  | Health check message. |
| `id` | integer |  | Dataset ID. |
| `is_sqllab_view` | boolean |  | If the dataset is a SQL Lab view. |
| `main_dttm_col` | string |  | The main temporal column. |
| `metrics` | array of object |  | Dataset metrics. |
| `name` | string |  | Dataset name. |
| `offset` | integer |  | Dataset offset. |
| `order_by_choices` | array of array of string |  | List of order by columns. |
| `params` | object |  | Extra params for the dataset. |
| `perm` | string |  | Permission expression. |
| `rls_filters` | array of `RlsFilter` |  | Row-level security filters applied to this dataset. |
| `schema` | string |  | Dataset schema. |
| `select_star` | string |  | Select all clause. |
| `sql` | string |  | A SQL statement that defines the dataset. |
| `table_name` | string |  | The name of the table associated with the dataset. |
| `template_params` | object |  | Table template params. |
| `time_grain_sqla` | array of array of string |  | List of temporal granularities supported by the dataset. |
| `type` | string |  | Dataset type. |
| `uid` | string |  | Dataset unique identifier. |
| `verbose_map` | object |  | Mapping from raw name to verbose name. |

## DatasetCacheWarmUpRequestSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `dashboard_id` | integer |  | The ID of the dashboard to get filters for when warming cache |
| `db_name` | string | yes | The name of the database where the table is located |
| `extra_filters` | string |  | Extra filters to apply when warming up cache |
| `table_name` | string | yes | The name of the table to warm up cache for |

## DatasetCacheWarmUpResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `result` | array of `DatasetCacheWarmUpResponseSingle` |  | A list of each chart's warmup status and errors if any |

## DatasetCacheWarmUpResponseSingle

| Field | Type | Required | Description |
|---|---|---|---|
| `chart_id` | integer |  | The ID of the chart the status belongs to |
| `viz_error` | string |  | Error that occurred when warming cache for chart |
| `viz_status` | string |  | Status of the underlying query for the viz |

## DatasetColumnsPut

| Field | Type | Required | Description |
|---|---|---|---|
| `advanced_data_type` | string |  |  |
| `column_name` | string | yes |  |
| `datetime_format` | string |  |  |
| `description` | string |  |  |
| `expression` | string |  |  |
| `extra` | string |  |  |
| `filterable` | boolean |  |  |
| `groupby` | boolean |  |  |
| `id` | integer |  |  |
| `is_active` | boolean |  |  |
| `is_dttm` | boolean |  |  |
| `python_date_format` | string |  |  |
| `type` | string |  |  |
| `uuid` | string (uuid) |  |  |
| `verbose_name` | string |  |  |

## DatasetColumnsRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## DatasetColumnsRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## DatasetColumnsRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## DatasetColumnsRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## DatasetDuplicateSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `base_model_id` | integer | yes |  |
| `table_name` | string | yes |  |

## DatasetMetricCurrencyPut

| Field | Type | Required | Description |
|---|---|---|---|
| `symbol` | string |  |  |
| `symbolPosition` | string |  |  |

## DatasetMetricRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## DatasetMetricRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## DatasetMetricRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## DatasetMetricRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## DatasetMetricsPut

| Field | Type | Required | Description |
|---|---|---|---|
| `currency` | allOf(`DatasetMetricCurrencyPut`) |  |  |
| `d3format` | string |  |  |
| `description` | string |  |  |
| `expression` | string | yes |  |
| `extra` | string |  |  |
| `id` | integer |  |  |
| `metric_name` | string | yes |  |
| `metric_type` | string |  |  |
| `uuid` | string (uuid) |  |  |
| `verbose_name` | string |  |  |
| `warning_text` | string |  |  |

## DatasetPurgeImpactCollection

| Field | Type | Required | Description |
|---|---|---|---|
| `count` | integer | yes |  |
| `restricted_count` | integer | yes |  |
| `result` | array of `DatasetPurgeImpactObject` | yes |  |

## DatasetPurgeImpactObject

| Field | Type | Required | Description |
|---|---|---|---|
| `archived` | boolean | yes |  |
| `name` | string | yes |  |
| `url` | string | yes |  |
| `uuid` | string (uuid) | yes |  |

## DatasetPurgeImpactSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `charts` | `DatasetPurgeImpactCollection` | yes |  |
| `dashboards` | `DatasetPurgeImpactCollection` | yes |  |
| `impact_token` | string | yes |  |

## DatasetPurgeRequestSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `confirmed_impact_token` | string | yes |  |

## DatasetRelatedChart

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `slice_name` | string |  |  |
| `viz_type` | string |  |  |

## DatasetRelatedCharts

| Field | Type | Required | Description |
|---|---|---|---|
| `count` | integer |  | Chart count |
| `restricted_count` | integer |  | Charts the current user cannot access |
| `result` | array of `DatasetRelatedChart` |  | A list of dashboards |

## DatasetRelatedDashboard

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `json_metadata` | object |  |  |
| `slug` | string |  |  |
| `title` | string |  |  |

## DatasetRelatedDashboards

| Field | Type | Required | Description |
|---|---|---|---|
| `count` | integer |  | Dashboard count |
| `restricted_count` | integer |  | Dashboards the current user cannot access |
| `result` | array of `DatasetRelatedDashboard` |  | A list of dashboards |

## DatasetRelatedObjectsResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `charts` | `DatasetRelatedCharts` |  |  |
| `dashboards` | `DatasetRelatedDashboards` |  |  |

## DatasetRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `always_filter_main_dttm` | boolean |  |  |
| `cache_timeout` | object |  |  |
| `catalog` | string |  |  |
| `changed_by` | `DatasetRestApi.get.User1` |  |  |
| `changed_on` | string (date-time) |  |  |
| `changed_on_humanized` | object |  |  |
| `column_formats` | object |  |  |
| `columns` | array of `DatasetRestApi.get.TableColumn` | yes |  |
| `created_by` | `DatasetRestApi.get.User` |  |  |
| `created_on` | string (date-time) |  |  |
| `created_on_humanized` | object |  |  |
| `currency_code_column` | string |  |  |
| `database` | `DatasetRestApi.get.Database` | yes |  |
| `datasource_name` | object |  |  |
| `datasource_type` | object |  |  |
| `default_endpoint` | string |  |  |
| `description` | string |  |  |
| `editors` | array of `DatasetRestApi.get.Subject` |  |  |
| `extra` | string |  |  |
| `fetch_values_predicate` | string |  |  |
| `filter_select_enabled` | boolean |  |  |
| `folders` | object |  |  |
| `granularity_sqla` | object |  |  |
| `id` | integer |  |  |
| `is_managed_externally` | boolean |  |  |
| `is_sqllab_view` | boolean |  |  |
| `kind` | object |  |  |
| `main_dttm_col` | string |  |  |
| `metrics` | array of `DatasetRestApi.get.SqlMetric` | yes |  |
| `name` | object |  |  |
| `normalize_columns` | boolean |  |  |
| `offset` | integer |  |  |
| `order_by_choices` | object |  |  |
| `schema` | string |  |  |
| `select_star` | object |  |  |
| `sql` | string |  |  |
| `table_name` | string | yes |  |
| `template_params` | string |  |  |
| `time_grain_sqla` | object |  |  |
| `uid` | object |  |  |
| `url` | object |  |  |
| `uuid` | string (uuid) |  |  |
| `verbose_map` | object |  |  |

## DatasetRestApi.get.Database

| Field | Type | Required | Description |
|---|---|---|---|
| `allow_multi_catalog` | object |  |  |
| `backend` | object |  |  |
| `database_name` | string | yes |  |
| `id` | integer |  |  |
| `uuid` | string (uuid) |  |  |

## DatasetRestApi.get.SqlMetric

| Field | Type | Required | Description |
|---|---|---|---|
| `certification_details` | object |  |  |
| `certified_by` | object |  |  |
| `changed_on` | string (date-time) |  |  |
| `created_on` | string (date-time) |  |  |
| `currency` | object |  |  |
| `d3format` | string |  |  |
| `description` | string |  |  |
| `expression` | string | yes |  |
| `extra` | string |  |  |
| `id` | integer |  |  |
| `is_certified` | object |  |  |
| `metric_name` | string | yes |  |
| `metric_type` | string |  |  |
| `uuid` | string (uuid) |  |  |
| `verbose_name` | string |  |  |
| `warning_markdown` | object |  |  |
| `warning_text` | string |  |  |

## DatasetRestApi.get.Subject

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | yes |  |
| `type` | integer | yes |  |

## DatasetRestApi.get.TableColumn

| Field | Type | Required | Description |
|---|---|---|---|
| `advanced_data_type` | string |  |  |
| `certification_details` | object |  |  |
| `certified_by` | object |  |  |
| `changed_on` | string (date-time) |  |  |
| `column_name` | string | yes |  |
| `created_on` | string (date-time) |  |  |
| `description` | string |  |  |
| `expression` | string |  |  |
| `extra` | string |  |  |
| `filterable` | boolean |  |  |
| `groupby` | boolean |  |  |
| `id` | integer |  |  |
| `is_active` | boolean |  |  |
| `is_certified` | object |  |  |
| `is_dttm` | boolean |  |  |
| `python_date_format` | string |  |  |
| `type` | string |  |  |
| `type_generic` | object |  |  |
| `uuid` | string (uuid) |  |  |
| `verbose_name` | string |  |  |
| `warning_markdown` | object |  |  |

## DatasetRestApi.get.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `last_name` | string | yes |  |

## DatasetRestApi.get.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `last_name` | string | yes |  |

## DatasetRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `catalog` | string |  |  |
| `changed_by` | `DatasetRestApi.get_list.User` |  |  |
| `changed_by_name` | object |  |  |
| `changed_on_delta_humanized` | object |  |  |
| `changed_on_utc` | object |  |  |
| `database` | `DatasetRestApi.get_list.Database` | yes |  |
| `datasource_type` | object |  |  |
| `default_endpoint` | string |  |  |
| `description` | string |  |  |
| `editors` | array of `DatasetRestApi.get_list.Subject` |  |  |
| `explore_url` | object |  |  |
| `extra` | string |  |  |
| `id` | integer |  |  |
| `kind` | object |  |  |
| `schema` | string |  |  |
| `sql` | string |  |  |
| `table_name` | string | yes |  |
| `uuid` | string (uuid) |  |  |

## DatasetRestApi.get_list.Database

| Field | Type | Required | Description |
|---|---|---|---|
| `database_name` | string | yes |  |
| `id` | integer |  |  |
| `uuid` | string (uuid) |  |  |

## DatasetRestApi.get_list.Subject

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | yes |  |
| `type` | integer | yes |  |

## DatasetRestApi.get_list.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## DatasetRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `always_filter_main_dttm` | boolean |  |  |
| `catalog` | string |  |  |
| `currency_code_column` | string |  |  |
| `database` | integer | yes |  |
| `editors` | array of integer |  |  |
| `external_url` | string |  |  |
| `is_managed_externally` | boolean |  |  |
| `normalize_columns` | boolean |  |  |
| `schema` | string |  |  |
| `sql` | string |  |  |
| `table_name` | string | yes |  |
| `template_params` | string |  |  |
| `uuid` | string (uuid) |  |  |

## DatasetRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `always_filter_main_dttm` | boolean |  |  |
| `cache_timeout` | integer |  |  |
| `catalog` | string |  |  |
| `columns` | array of `DatasetColumnsPut` |  |  |
| `currency_code_column` | string |  |  |
| `database_id` | integer |  |  |
| `default_endpoint` | string |  |  |
| `description` | string |  |  |
| `editors` | array of integer |  |  |
| `external_url` | string |  |  |
| `extra` | string |  |  |
| `fetch_values_predicate` | string |  |  |
| `filter_select_enabled` | boolean |  |  |
| `folders` | array of `Folder` |  |  |
| `is_managed_externally` | boolean |  |  |
| `is_sqllab_view` | boolean |  |  |
| `main_dttm_col` | string |  |  |
| `metrics` | array of `DatasetMetricsPut` |  |  |
| `normalize_columns` | boolean |  |  |
| `offset` | integer |  |  |
| `schema` | string |  |  |
| `sql` | string |  |  |
| `table_name` | string |  |  |
| `template_params` | string |  |  |
| `uuid` | string (uuid) |  |  |

## Datasource

| Field | Type | Required | Description |
|---|---|---|---|
| `catalog` | string |  | Datasource catalog |
| `database_name` | string |  | Datasource name |
| `datasource_name` | string |  | The datasource name. |
| `datasource_type` | string enum: table, dataset, query, saved_query, view, semantic_view | yes | The type of dataset/datasource identified on `datasource_id`. |
| `schema` | string |  | Datasource schema |

## DatasourceQueryOrder

| Field | Type | Required | Description |
|---|---|---|---|
| `column` | string | yes | Metric or dimension name to sort by. |
| `descending` | boolean |  | Sort this column descending. |

## DatasourceQuerySchema

| Field | Type | Required | Description |
|---|---|---|---|
| `cache_timeout` | integer |  | Seconds to cache for; -1 disables caching. |
| `dimensions` | array of |  | Dimension/column names to group by. |
| `filters` | array of `ChartDataFilter` |  | Filters to apply, AND-ed together. |
| `force` | boolean |  |  |
| `limit` | integer |  | Rows to return. Also clamped server-side by ROW_LIMIT. |
| `metrics` | array of |  | Saved metric names, or ad-hoc metric objects (datasets only). See ChartDataAdhocMetricSchema. |
| `offset` | integer |  | Rows to skip, for pagination. |
| `order` | array of `DatasourceQueryOrder` |  | Ordering terms, applied in sequence. Each carries its own direction. |
| `result_format` | object enum: csv, json, xlsx, arrow |  | 'json' (default) or 'arrow' for an Arrow IPC stream. |
| `time_column` | string |  | Temporal column the time range applies to. Inferred from the datasource when omitted. |
| `time_grain` | string |  | ISO 8601 duration, e.g. 'P1D' or 'PT1H'. |
| `time_range` | string |  | e.g. 'Last 30 days' or '2024-01-01 : 2024-12-31'. |
| `use_cache` | boolean |  |  |

## DistincResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `count` | integer |  | The total number of distinct values |
| `result` | array of `DistinctResultResponse` |  |  |

## DistinctResultResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `text` | string |  | The distinct item |

## EmbeddedDashboardConfig

| Field | Type | Required | Description |
|---|---|---|---|
| `allowed_domains` | array of string | yes |  |

## EmbeddedDashboardResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `allowed_domains` | array of string |  |  |
| `changed_by` | `User1` |  |  |
| `changed_on` | string (date-time) |  |  |
| `dashboard_id` | string |  |  |
| `uuid` | string |  |  |

## EmbeddedDashboardRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `uuid` | string (uuid) |  |  |

## EmbeddedDashboardRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `uuid` | string (uuid) |  |  |

## EmbeddedDashboardRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `uuid` | string (uuid) |  |  |

## EmbeddedDashboardRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `uuid` | string (uuid) |  |  |

## EngineInformation

| Field | Type | Required | Description |
|---|---|---|---|
| `disable_ssh_tunneling` | boolean |  | SSH tunnel is not available to the database |
| `identifier_quote` | allOf(`IdentifierQuote`) |  | Characters used to quote identifiers for this dialect |
| `supports_dynamic_catalog` | boolean |  | The database supports multiple catalogs in a single connection |
| `supports_file_upload` | boolean |  | Users can upload files to the database |
| `supports_oauth2` | boolean |  | The database supports OAuth2 |
| `supports_offset` | boolean |  | The database supports OFFSET in SQL queries. Engines like Elasticsearch SQL return False. |
| `supports_schemas` | boolean |  | The database uses schemas to organize tables |

## EstimateQueryCostSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `catalog` | string |  | The database catalog |
| `database_id` | integer | yes | The database id |
| `schema` | string |  | The database schema |
| `sql` | string | yes | The SQL query to estimate |
| `template_params` | object |  | The SQL query template params |

## ExecutePayloadSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `catalog` | string |  |  |
| `client_id` | string |  |  |
| `ctas_method` | string |  |  |
| `database_id` | integer | yes |  |
| `expand_data` | boolean |  |  |
| `queryLimit` | integer |  |  |
| `runAsync` | boolean |  |  |
| `schema` | string |  |  |
| `select_as_cta` | boolean |  |  |
| `sql` | string | yes |  |
| `sql_editor_id` | string |  |  |
| `tab` | string |  |  |
| `templateParams` | string |  |  |
| `tmp_table_name` | string |  |  |

## ExploreContextSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `dataset` | `Dataset` |  |  |
| `form_data` | object |  | Form data from the Explore controls used to form the chart's data query. |
| `message` | string |  | Any message related to the processed request. |
| `slice` | `Slice` |  |  |

## ExplorePermalinkStateSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `chartState` | object |  | Chart-level state for stateful tables (column filters, sorting, column order) |
| `formData` | object | yes | Chart form data |
| `urlParams` | array of object |  | URL Parameters |

## Folder

| Field | Type | Required | Description |
|---|---|---|---|
| `children` | array of `Folder` |  |  |
| `description` | string |  |  |
| `name` | string |  |  |
| `type` | string enum: metric, column, folder |  |  |
| `uuid` | string (uuid) | yes |  |

## FormDataPostSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `chart_id` | integer |  | The chart ID |
| `datasource_id` | integer | yes | The datasource ID |
| `datasource_type` | string enum: table, dataset, query, saved_query, view, semantic_view | yes | The datasource type |
| `form_data` | string | yes | Any type of JSON supported text. |

## FormDataPutSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `chart_id` | integer |  | The chart ID |
| `datasource_id` | integer | yes | The datasource ID |
| `datasource_type` | string enum: table, dataset, query, saved_query, view, semantic_view | yes | The datasource type |
| `form_data` | string | yes | Any type of JSON supported text. |

## FormatQueryPayloadSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `database_id` | integer |  | The database id |
| `engine` | string |  |  |
| `sql` | string | yes |  |
| `template_params` | string |  | The SQL query template params as JSON string |

## GetFavStarIdsSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `result` | array of `ChartFavStarResponseResult` |  | A list of results for each corresponding chart in the request |

## GetOrCreateDatasetSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `always_filter_main_dttm` | boolean |  |  |
| `catalog` | string |  | The catalog the table belongs to |
| `database_id` | integer | yes | ID of database table belongs to |
| `normalize_columns` | boolean |  |  |
| `schema` | string |  | The schema the table belongs to |
| `table_name` | string | yes | Name of table |
| `template_params` | string |  | Template params for the table |

## GroupPostSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  | Group description |
| `label` | string |  | Group label |
| `name` | string | yes | Group name |
| `roles` | array of integer |  | Group roles |
| `users` | array of integer |  | Group users |

## GroupPutSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  | Group description |
| `label` | string |  | Group label |
| `name` | string |  | Group name |
| `roles` | array of integer |  | Group roles |
| `users` | array of integer |  | Group users |

## GuestTokenCreate

| Field | Type | Required | Description |
|---|---|---|---|
| `datasets` | array of integer |  | Optional allowlist of dataset IDs the guest may access. When omitted all datasets linked to the embedded dashboard are accessible, preserving the default behaviour. |
| `resources` | array of `Resource` | yes |  |
| `rls` | array of `RlsRule` | yes |  |
| `user` | `User2` |  |  |

## IdentifierQuote

| Field | Type | Required | Description |
|---|---|---|---|
| `end` | string |  | Character that closes a quoted identifier |
| `escape_by_doubling` | boolean |  | Whether an embedded closing-quote character is escaped by doubling it (True) or with a backslash escape (False, e.g. BigQuery's GoogleSQL backtick identifiers) |
| `start` | string |  | Character that opens a quoted identifier |

## LogRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `action` | string |  |  |
| `dashboard_id` | integer |  |  |
| `dttm` | string (date-time) |  |  |
| `duration_ms` | integer |  |  |
| `json` | string |  |  |
| `referrer` | string |  |  |
| `slice_id` | integer |  |  |
| `user` | `LogRestApi.get.User` |  |  |
| `user_id` | object |  |  |

## LogRestApi.get.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `last_name` | string | yes |  |
| `username` | string | yes |  |

## LogRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `action` | string |  |  |
| `dashboard_id` | integer |  |  |
| `dttm` | string (date-time) |  |  |
| `duration_ms` | integer |  |  |
| `json` | string |  |  |
| `referrer` | string |  |  |
| `slice_id` | integer |  |  |
| `user` | `LogRestApi.get_list.User` |  |  |
| `user_id` | object |  |  |

## LogRestApi.get_list.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `last_name` | string | yes |  |
| `username` | string | yes |  |

## LogRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## LogRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `action` | string |  |  |
| `dttm` | string (date-time) |  |  |
| `json` | string |  |  |
| `user` | object |  |  |

## PermissionApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | yes |  |

## PermissionApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | yes |  |

## PermissionApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes |  |

## PermissionApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes |  |

## QueryExecutionResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `columns` | array of object |  |  |
| `data` | array of object |  |  |
| `expanded_columns` | array of object |  |  |
| `query` | `QueryResult` |  |  |
| `query_id` | integer |  |  |
| `selected_columns` | array of object |  |  |
| `status` | string |  |  |

## QueryRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `changed_on` | string (date-time) |  |  |
| `client_id` | string | yes |  |
| `database` | `QueryRestApi.get.Database` | yes |  |
| `end_result_backend_time` | number |  |  |
| `end_time` | number |  |  |
| `error_message` | string |  |  |
| `executed_sql` | string |  |  |
| `id` | integer |  |  |
| `limit` | integer |  |  |
| `progress` | integer |  |  |
| `results_key` | string |  |  |
| `rows` | integer |  |  |
| `schema` | string |  |  |
| `select_as_cta` | boolean |  |  |
| `select_as_cta_used` | boolean |  |  |
| `select_sql` | string |  |  |
| `sql` | string |  |  |
| `sql_editor_id` | string |  |  |
| `start_running_time` | number |  |  |
| `start_time` | number |  |  |
| `status` | string |  |  |
| `tab_name` | string |  |  |
| `tmp_schema_name` | string |  |  |
| `tmp_table_name` | string |  |  |
| `tracking_url` | object |  |  |

## QueryRestApi.get.Database

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## QueryRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `changed_on` | string (date-time) |  |  |
| `database` | `Database1` |  |  |
| `end_time` | number |  |  |
| `executed_sql` | string |  |  |
| `id` | integer |  |  |
| `rows` | integer |  |  |
| `schema` | string |  |  |
| `sql` | string |  |  |
| `sql_tables` | object |  |  |
| `start_running_time` | number |  |  |
| `start_time` | number |  |  |
| `status` | string |  |  |
| `tab_name` | string |  |  |
| `tmp_table_name` | string |  |  |
| `tracking_url` | string |  |  |
| `user` | `User` |  |  |

## QueryRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## QueryRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## QueryResult

| Field | Type | Required | Description |
|---|---|---|---|
| `changed_on` | string (date-time) |  |  |
| `ctas` | boolean |  |  |
| `db` | string |  |  |
| `dbId` | integer |  |  |
| `endDttm` | number |  |  |
| `errorMessage` | string |  |  |
| `executedSql` | string |  |  |
| `extra` | object |  |  |
| `id` | string |  |  |
| `limit` | integer |  |  |
| `limitingFactor` | string |  |  |
| `progress` | integer |  |  |
| `queryId` | integer |  |  |
| `resultsKey` | string |  |  |
| `rows` | integer |  |  |
| `schema` | string |  |  |
| `serverId` | integer |  |  |
| `sql` | string |  |  |
| `sqlEditorId` | string |  |  |
| `startDttm` | number |  |  |
| `state` | string |  |  |
| `tab` | string |  |  |
| `tempSchema` | string |  |  |
| `tempTable` | string |  |  |
| `trackingUrl` | string |  |  |
| `user` | string |  |  |
| `userId` | integer |  |  |

## RLSRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `clause` | string |  | clause_description |
| `description` | string |  | description_description |
| `filter_type` | string enum: Regular, Base |  | filter_type_description |
| `group_key` | string |  | group_key_description |
| `id` | integer |  | id_description |
| `name` | string |  | name_description |
| `subjects` | array of `SubjectResponse` |  |  |
| `tables` | array of `Tables` |  |  |

## RLSRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `changed_by` | `User` |  |  |
| `changed_on_delta_humanized` | object |  |  |
| `clause` | string |  | clause_description |
| `description` | string |  | description_description |
| `filter_type` | string enum: Regular, Base |  | filter_type_description |
| `group_key` | string |  | group_key_description |
| `id` | integer |  | id_description |
| `name` | string |  | name_description |
| `subjects` | array of `SubjectResponse` |  |  |
| `tables` | array of `Tables` |  |  |

## RLSRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `clause` | string | yes | clause_description |
| `description` | string |  | description_description |
| `filter_type` | string enum: Regular, Base | yes | filter_type_description |
| `group_key` | string |  | group_key_description |
| `name` | string | yes | name_description |
| `subjects` | array of integer |  | Subjects (users, roles, groups) associated with this RLS rule. For regular filters, the rule applies to these subjects. For base filters, these subjects are excluded from the filter. |
| `tables` | array of integer | yes | tables_description |

## RLSRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `clause` | string |  | clause_description |
| `description` | string |  | description_description |
| `filter_type` | string enum: Regular, Base |  | filter_type_description |
| `group_key` | string |  | group_key_description |
| `name` | string |  | name_description |
| `subjects` | array of integer |  | Subjects (users, roles, groups) associated with this RLS rule. For regular filters, the rule applies to these subjects. For base filters, these subjects are excluded from the filter. |
| `tables` | array of integer |  | tables_description |

## RecentActivity

| Field | Type | Required | Description |
|---|---|---|---|
| `action` | string |  | Action taken describing type of activity |
| `item_title` | string |  | Title of item |
| `item_type` | string |  | Type of item, e.g. slice or dashboard |
| `item_url` | string |  | URL to item |
| `time` | number |  | Time of activity, in epoch milliseconds |
| `time_delta_humanized` | string |  | Human-readable description of how long ago activity took place. |

## RecentActivityResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `result` | array of `RecentActivity` |  | A list of recent activity objects |

## RecentActivitySchema

| Field | Type | Required | Description |
|---|---|---|---|
| `action` | string |  | Action taken describing type of activity |
| `item_title` | string |  | Title of item |
| `item_type` | string |  | Type of item, e.g. slice or dashboard |
| `item_url` | string |  | URL to item |
| `time` | number |  | Time of activity, in epoch milliseconds |
| `time_delta_humanized` | string |  | Human-readable description of how long ago activity took place. |

## RelatedResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `count` | integer |  | The total number of related values |
| `result` | array of `RelatedResultResponse` |  |  |

## RelatedResultResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `extra` | object |  | The extra metadata for related item |
| `text` | string |  | The related item string representation |
| `value` | integer |  | The related item identifier |

## ReportExecutionLogRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `end_dttm` | string (date-time) |  |  |
| `error_message` | string |  |  |
| `id` | integer |  |  |
| `scheduled_dttm` | string (date-time) | yes |  |
| `start_dttm` | string (date-time) |  |  |
| `state` | string | yes |  |
| `uuid` | string (uuid) |  |  |
| `value` | number |  |  |
| `value_row_json` | string |  |  |

## ReportExecutionLogRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `end_dttm` | string (date-time) |  |  |
| `error_message` | string |  |  |
| `id` | integer |  |  |
| `scheduled_dttm` | string (date-time) | yes |  |
| `start_dttm` | string (date-time) |  |  |
| `state` | string | yes |  |
| `uuid` | string (uuid) |  |  |
| `value` | number |  |  |
| `value_row_json` | string |  |  |

## ReportExecutionLogRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## ReportExecutionLogRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## ReportRecipient

| Field | Type | Required | Description |
|---|---|---|---|
| `recipient_config_json` | `ReportRecipientConfigJSON` |  |  |
| `type` | string enum: Email, Slack, SlackV2, Webhook | yes | The recipient type, check spec for valid options |

## ReportRecipientConfigJSON

| Field | Type | Required | Description |
|---|---|---|---|
| `bccTarget` | string |  |  |
| `ccTarget` | string |  |  |
| `target` | string |  |  |

## ReportScheduleRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `active` | boolean |  |  |
| `chart` | `ReportScheduleRestApi.get.Slice` |  |  |
| `context_markdown` | string |  |  |
| `creation_method` | string |  |  |
| `crontab` | string | yes |  |
| `custom_width` | integer |  |  |
| `dashboard` | `ReportScheduleRestApi.get.Dashboard` |  |  |
| `database` | `ReportScheduleRestApi.get.Database` |  |  |
| `description` | string |  |  |
| `editors` | array of `ReportScheduleRestApi.get.Subject` |  |  |
| `email_subject` | string |  |  |
| `extra` | object |  |  |
| `force_screenshot` | boolean |  |  |
| `grace_period` | integer |  |  |
| `id` | integer |  |  |
| `include_cta` | boolean |  |  |
| `last_eval_dttm` | string (date-time) |  |  |
| `last_state` | string |  |  |
| `last_value` | number |  |  |
| `last_value_row_json` | string |  |  |
| `log_retention` | integer |  |  |
| `name` | string | yes |  |
| `recipients` | array of `ReportScheduleRestApi.get.ReportRecipients` | yes |  |
| `report_format` | string |  |  |
| `retry_max_attempts` | integer |  |  |
| `retry_notify_owners` | boolean |  |  |
| `retry_notify_recipients` | boolean |  |  |
| `retry_on_failure` | boolean |  |  |
| `send_failed_reports` | boolean |  |  |
| `sql` | string |  |  |
| `timezone` | string |  |  |
| `type` | string | yes |  |
| `validator_config_json` | string |  |  |
| `validator_type` | string |  |  |
| `working_timeout` | integer |  |  |

## ReportScheduleRestApi.get.Dashboard

| Field | Type | Required | Description |
|---|---|---|---|
| `dashboard_title` | string |  |  |
| `id` | integer |  |  |

## ReportScheduleRestApi.get.Database

| Field | Type | Required | Description |
|---|---|---|---|
| `database_name` | string | yes |  |
| `id` | integer |  |  |

## ReportScheduleRestApi.get.ReportRecipients

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `recipient_config_json` | string |  |  |
| `type` | string | yes |  |

## ReportScheduleRestApi.get.Slice

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `slice_name` | string |  |  |
| `viz_type` | string |  |  |

## ReportScheduleRestApi.get.Subject

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | yes |  |
| `type` | integer | yes |  |

## ReportScheduleRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `active` | boolean |  |  |
| `changed_by` | `ReportScheduleRestApi.get_list.User` |  |  |
| `changed_on` | string (date-time) |  |  |
| `changed_on_delta_humanized` | object |  |  |
| `chart_id` | object |  |  |
| `created_by` | `ReportScheduleRestApi.get_list.User1` |  |  |
| `created_on` | string (date-time) |  |  |
| `creation_method` | string |  |  |
| `crontab` | string | yes |  |
| `crontab_humanized` | object |  |  |
| `dashboard_id` | object |  |  |
| `description` | string |  |  |
| `editors` | array of `ReportScheduleRestApi.get_list.Subject` |  |  |
| `extra` | object |  |  |
| `id` | integer |  |  |
| `last_eval_dttm` | string (date-time) |  |  |
| `last_state` | string |  |  |
| `name` | string | yes |  |
| `recipients` | array of `ReportScheduleRestApi.get_list.ReportRecipients` | yes |  |
| `report_format` | string |  |  |
| `retry_max_attempts` | integer |  |  |
| `retry_notify_owners` | boolean |  |  |
| `retry_notify_recipients` | boolean |  |  |
| `retry_on_failure` | boolean |  |  |
| `send_failed_reports` | boolean |  |  |
| `timezone` | string |  |  |
| `type` | string | yes |  |

## ReportScheduleRestApi.get_list.ReportRecipients

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `type` | string | yes |  |

## ReportScheduleRestApi.get_list.Subject

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `label` | string | yes |  |
| `type` | integer | yes |  |

## ReportScheduleRestApi.get_list.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `last_name` | string | yes |  |

## ReportScheduleRestApi.get_list.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `last_name` | string | yes |  |

## ReportScheduleRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `active` | boolean |  |  |
| `chart` | integer |  |  |
| `context_markdown` | string |  | Markdown description |
| `creation_method` | object enum: charts, dashboards, alerts_reports |  | Creation method is used to inform the frontend whether the report/alert was created in the dashboard, chart, or alerts and reports UI. |
| `crontab` | string | yes | A CRON expression.[Crontab Guru](https://crontab.guru/) is a helpful resource that can help you craft a CRON expression. |
| `custom_width` | integer |  | Custom width of the screenshot in pixels |
| `dashboard` | integer |  |  |
| `database` | integer |  |  |
| `description` | string |  | Use a nice description to give context to this Alert/Report |
| `editors` | array of integer |  |  |
| `email_subject` | string |  | The report schedule subject line |
| `extra` | object |  |  |
| `force_screenshot` | boolean |  |  |
| `grace_period` | integer |  | Once an alert is triggered, how long, in seconds, before Superset nags you again. (in seconds) |
| `include_cta` | boolean |  | Whether to include the call-to-action link back to Superset (e.g. 'Explore in Superset') in the delivered notifications |
| `log_retention` | integer |  | How long to keep the logs around for this report (in days) |
| `name` | string | yes | The report schedule name. |
| `recipients` | array of `ReportRecipient` |  |  |
| `report_format` | string enum: PDF, PNG, CSV, XLSX, TEXT |  |  |
| `retry_max_attempts` | integer |  | Maximum number of retry attempts (1–10) |
| `retry_notify_owners` | boolean |  | Notify report owners on each retry attempt |
| `retry_notify_recipients` | boolean |  | Notify report recipients on each retry attempt |
| `retry_on_failure` | boolean |  | Enable automatic retries on report failure |
| `send_failed_reports` | boolean |  | Send the failed report to all recipients after retries are exhausted |
| `sql` | string |  | A SQL statement that defines whether the alert should get triggered or not. The query is expected to return either NULL or a number value. |
| `timezone` | string enum: Africa/Abidjan, Africa/Accra, Africa/Addis_Ababa, Africa/Algiers, Africa/Asmara, Africa/Asmera, Africa/Bamako, Africa/Bangui, Africa/Banjul, Africa/Bissau, Africa/Blantyre, Africa/Brazzaville |  | A timezone string that represents the location of the timezone. |
| `type` | string enum: Alert, Report | yes | The report schedule type |
| `validator_config_json` | `ValidatorConfigJSON` |  |  |
| `validator_type` | string enum: not null, operator |  | Determines when to trigger alert based off value from alert query. Alerts will be triggered with these validator types: - Not Null - When the return value is Not NULL, Empty, or 0 - Operator - When `sql_return_value comparison_operator threshold` is True e.g. `50 <= 75`<br>Supports the comparison operators <, <=, >, >=, ==, and != |
| `working_timeout` | integer |  | If an alert is staled at a working state, how long until it's state is reset to error |

## ReportScheduleRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `active` | boolean |  |  |
| `chart` | integer |  |  |
| `context_markdown` | string |  | Markdown description |
| `creation_method` | object enum: charts, dashboards, alerts_reports, None |  | Creation method is used to inform the frontend whether the report/alert was created in the dashboard, chart, or alerts and reports UI. |
| `crontab` | string |  | A CRON expression.[Crontab Guru](https://crontab.guru/) is a helpful resource that can help you craft a CRON expression. |
| `custom_width` | integer |  | Custom width of the screenshot in pixels |
| `dashboard` | integer |  |  |
| `database` | integer |  |  |
| `description` | string |  | Use a nice description to give context to this Alert/Report |
| `editors` | array of integer |  |  |
| `email_subject` | string |  | The report schedule subject line |
| `extra` | object |  |  |
| `force_screenshot` | boolean |  |  |
| `grace_period` | integer |  | Once an alert is triggered, how long, in seconds, before Superset nags you again. (in seconds) |
| `include_cta` | boolean |  | Whether to include the call-to-action link back to Superset (e.g. 'Explore in Superset') in the delivered notifications |
| `log_retention` | integer |  | How long to keep the logs around for this report (in days) |
| `name` | string |  | The report schedule name. |
| `recipients` | array of `ReportRecipient` |  |  |
| `report_format` | string enum: PDF, PNG, CSV, XLSX, TEXT |  |  |
| `retry_max_attempts` | integer |  | Maximum number of retry attempts (1–10) |
| `retry_notify_owners` | boolean |  | Notify report owners on each retry attempt |
| `retry_notify_recipients` | boolean |  | Notify report recipients on each retry attempt |
| `retry_on_failure` | boolean |  | Enable automatic retries on report failure |
| `send_failed_reports` | boolean |  | Send the failed report to all recipients after retries are exhausted |
| `sql` | string |  | A SQL statement that defines whether the alert should get triggered or not. The query is expected to return either NULL or a number value. |
| `timezone` | string enum: Africa/Abidjan, Africa/Accra, Africa/Addis_Ababa, Africa/Algiers, Africa/Asmara, Africa/Asmera, Africa/Bamako, Africa/Bangui, Africa/Banjul, Africa/Bissau, Africa/Blantyre, Africa/Brazzaville |  | A timezone string that represents the location of the timezone. |
| `type` | string enum: Alert, Report |  | The report schedule type |
| `validator_config_json` | `ValidatorConfigJSON` |  |  |
| `validator_type` | string enum: not null, operator, None |  | Determines when to trigger alert based off value from alert query. Alerts will be triggered with these validator types: - Not Null - When the return value is Not NULL, Empty, or 0 - Operator - When `sql_return_value comparison_operator threshold` is True e.g. `50 <= 75`<br>Supports the comparison operators <, <=, >, >=, ==, and != |
| `working_timeout` | integer |  | If an alert is staled at a working state, how long until it's state is reset to error |

## Resource

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes |  |
| `type` | object enum: dashboard | yes |  |

## RlsFilter

| Field | Type | Required | Description |
|---|---|---|---|
| `clause` | string |  | RLS filter clause. |
| `filter_type` | string |  | RLS filter type. |
| `group_key` | string |  | RLS filter group key. |
| `id` | integer |  | RLS filter ID. |
| `inherited` | boolean |  | If the filter is inherited from underlying physical tables. |
| `name` | string |  | RLS filter name. |
| `roles` | array of `RlsRole` |  | Roles associated with the RLS filter. |

## RlsRole

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  | Role ID. |
| `name` | string |  | Role name. |

## RlsRule

| Field | Type | Required | Description |
|---|---|---|---|
| `clause` | string | yes |  |
| `dataset` | integer |  |  |

## RoleGroupPutSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `group_ids` | array of integer | yes | List of group ids |

## RolePermissionListSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `permission_name` | string |  |  |
| `view_menu_name` | string |  |  |

## RolePermissionPostSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `permission_view_menu_ids` | array of integer | yes | List of permission view menu id |

## RoleResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  |
| `permission_ids` | array of integer |  |  |
| `user_ids` | array of integer |  |  |

## RoleUserPutSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `user_ids` | array of integer | yes | List of user ids |

## RolesResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `count` | integer |  |  |
| `ids` | array of integer |  |  |
| `result` | array of `RoleResponseSchema` |  |  |

## SQLLabBootstrapDatabase

| Field | Type | Required | Description |
|---|---|---|---|
| `allow_ctas` | boolean |  |  |
| `allow_cvas` | boolean |  |  |
| `allow_dml` | boolean |  |  |
| `allow_file_upload` | boolean |  |  |
| `allow_multi_catalog` | boolean |  |  |
| `allow_run_async` | boolean |  |  |
| `allows_cost_estimate` | boolean |  |  |
| `allows_subquery` | boolean |  |  |
| `allows_virtual_table_explore` | boolean |  |  |
| `backend` | string |  | The database backend |
| `database_name` | string |  | The database name |
| `disable_data_preview` | boolean |  |  |
| `disable_drill_to_detail` | boolean |  |  |
| `engine_information` | allOf(`EngineInformation`) |  | Dialect capabilities, including identifier_quote |
| `expose_in_sqllab` | boolean |  |  |
| `force_ctas_schema` | string |  |  |
| `id` | integer |  | The database id |

## SQLLabBootstrapSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `active_tab` | `TabState` |  |  |
| `databases` | object |  |  |
| `queries` | object |  |  |
| `tab_state_ids` | array of string |  |  |

## SavedQueryRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `catalog` | string |  |  |
| `changed_by` | `SavedQueryRestApi.get.User` |  |  |
| `changed_on` | string (date-time) |  |  |
| `changed_on_delta_humanized` | object |  |  |
| `created_by` | `SavedQueryRestApi.get.User1` |  |  |
| `database` | `SavedQueryRestApi.get.Database` |  |  |
| `description` | string |  |  |
| `id` | integer |  |  |
| `label` | string |  |  |
| `schema` | string |  |  |
| `sql` | string |  |  |
| `sql_tables` | object |  |  |
| `template_parameters` | string |  |  |

## SavedQueryRestApi.get.Database

| Field | Type | Required | Description |
|---|---|---|---|
| `database_name` | string | yes |  |
| `id` | integer |  |  |

## SavedQueryRestApi.get.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## SavedQueryRestApi.get.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## SavedQueryRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `catalog` | string |  |  |
| `changed_by` | `SavedQueryRestApi.get_list.User` |  |  |
| `changed_on` | string (date-time) |  |  |
| `changed_on_delta_humanized` | object |  |  |
| `created_by` | `SavedQueryRestApi.get_list.User1` |  |  |
| `created_on` | string (date-time) |  |  |
| `database` | `SavedQueryRestApi.get_list.Database` |  |  |
| `db_id` | object |  |  |
| `description` | string |  |  |
| `extra` | object |  |  |
| `id` | integer |  |  |
| `label` | string |  |  |
| `last_run_delta_humanized` | object |  |  |
| `rows` | integer |  |  |
| `schema` | string |  |  |
| `sql` | string |  |  |
| `sql_tables` | object |  |  |
| `tags` | array of `SavedQueryRestApi.get_list.Tag` |  |  |

## SavedQueryRestApi.get_list.Database

| Field | Type | Required | Description |
|---|---|---|---|
| `database_name` | string | yes |  |
| `id` | integer |  |  |

## SavedQueryRestApi.get_list.Tag

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  |
| `type` | object enum: 1, 2, 3, 4 |  |  |

## SavedQueryRestApi.get_list.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## SavedQueryRestApi.get_list.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## SavedQueryRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `catalog` | string |  |  |
| `db_id` | object |  |  |
| `description` | string |  |  |
| `extra_json` | string |  |  |
| `label` | string |  |  |
| `schema` | string |  |  |
| `sql` | string |  |  |
| `template_parameters` | string |  |  |

## SavedQueryRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `catalog` | string |  |  |
| `db_id` | object |  |  |
| `description` | string |  |  |
| `extra_json` | string |  |  |
| `label` | string |  |  |
| `schema` | string |  |  |
| `sql` | string |  |  |
| `template_parameters` | string |  |  |

## SchemasResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `result` | array of string |  |  |

## SelectStarResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `result` | string |  | SQL select star |

## Slice

| Field | Type | Required | Description |
|---|---|---|---|
| `cache_timeout` | integer |  | Duration (in seconds) of the caching timeout for this chart. |
| `certification_details` | string |  | Details of the certification. |
| `certified_by` | string |  | Person or group that has certified this dashboard. |
| `changed_on` | string (date-time) |  | Timestamp of the last modification. |
| `changed_on_humanized` | string |  | Timestamp of the last modification in human readable form. |
| `datasource` | string |  | Datasource identifier. |
| `description` | string |  | Slice description. |
| `description_markeddown` | string |  | Sanitized HTML version of the chart description. |
| `edit_url` | string |  | The URL for editing the slice. |
| `editors` | array of `SubjectResponse` |  | List of editors |
| `form_data` | object |  | Form data associated with the slice. |
| `is_managed_externally` | boolean |  | If the chart is managed outside externally. |
| `modified` | string |  | Last modification in human readable form. |
| `query_context` | object |  | The context associated with the query. |
| `slice_id` | integer |  | The slice ID. |
| `slice_name` | string |  | The slice name. |
| `slice_url` | string |  | The slice URL. |

## SqlLabPermalinkSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `autorun` | boolean |  |  |
| `catalog` | string |  | The catalog name of the query |
| `dbId` | integer | yes | The id of the database |
| `name` | string | yes | The label of the editor tab |
| `schema` | string |  | The schema name of the query |
| `sql` | string | yes | SQL query text |
| `templateParams` | string |  | stringfied JSON string for template parameters |

## StopQuerySchema

| Field | Type | Required | Description |
|---|---|---|---|
| `client_id` | string |  |  |

## SubjectResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `img` | string |  |  |
| `label` | string |  |  |
| `secondary_label` | string |  |  |
| `type` | integer |  |  |

## SubjectRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `active` | boolean |  |  |
| `changed_by` | `SubjectRestApi.get.User1` |  |  |
| `changed_on` | string (date-time) |  |  |
| `created_on` | string (date-time) |  |  |
| `extra_search` | string |  |  |
| `group` | `SubjectRestApi.get.Group` |  |  |
| `group_id` | object |  |  |
| `id` | integer |  |  |
| `img` | object |  |  |
| `label` | string | yes |  |
| `role` | `SubjectRestApi.get.Role` |  |  |
| `role_id` | object |  |  |
| `secondary_label` | string |  |  |
| `type` | integer | yes |  |
| `user` | `SubjectRestApi.get.User` |  |  |
| `user_id` | object |  |  |
| `uuid` | string (uuid) |  |  |

## SubjectRestApi.get.Group

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  |  |
| `id` | integer |  |  |
| `label` | string |  |  |
| `name` | string | yes |  |

## SubjectRestApi.get.Role

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | yes |  |

## SubjectRestApi.get.User

| Field | Type | Required | Description |
|---|---|---|---|
| `active` | boolean |  |  |
| `email` | string | yes |  |
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |
| `username` | string | yes |  |

## SubjectRestApi.get.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `last_name` | string | yes |  |

## SubjectRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `active` | boolean |  |  |
| `changed_by` | `SubjectRestApi.get_list.User` |  |  |
| `changed_on` | string (date-time) |  |  |
| `created_on` | string (date-time) |  |  |
| `extra_search` | string |  |  |
| `group_id` | object |  |  |
| `id` | integer |  |  |
| `img` | object |  |  |
| `label` | string | yes |  |
| `role_id` | object |  |  |
| `secondary_label` | string |  |  |
| `type` | integer | yes |  |
| `user_id` | object |  |  |
| `uuid` | string (uuid) |  |  |

## SubjectRestApi.get_list.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `last_name` | string | yes |  |

## SubjectRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## SubjectRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## SupersetGroupApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  |  |
| `id` | integer |  |  |
| `label` | string |  |  |
| `name` | string | yes |  |
| `roles` | array of `SupersetGroupApi.get.Role` |  |  |
| `users` | array of `SupersetGroupApi.get.User` |  |  |

## SupersetGroupApi.get.Role

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | yes |  |

## SupersetGroupApi.get.User

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `username` | string | yes |  |

## SupersetGroupApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  |  |
| `id` | integer |  |  |
| `label` | string |  |  |
| `name` | string | yes |  |
| `roles` | array of `SupersetGroupApi.get_list.Role` |  |  |
| `users` | array of `SupersetGroupApi.get_list.User` |  |  |

## SupersetGroupApi.get_list.Role

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | yes |  |

## SupersetGroupApi.get_list.User

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `username` | string | yes |  |

## SupersetGroupApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  | Group description |
| `label` | string |  | Group label |
| `name` | string | yes | Group name |
| `roles` | array of integer |  | Group roles |
| `users` | array of integer |  | Group users |

## SupersetGroupApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  | Group description |
| `label` | string |  | Group label |
| `name` | string |  | Group name |
| `roles` | array of integer |  | Group roles |
| `users` | array of integer |  | Group users |

## SupersetPermissionViewMenuApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `permission` | `SupersetPermissionViewMenuApi.get.Permission` | yes |  |
| `view_menu` | `SupersetPermissionViewMenuApi.get.ViewMenu` | yes |  |

## SupersetPermissionViewMenuApi.get.Permission

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes |  |

## SupersetPermissionViewMenuApi.get.ViewMenu

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes |  |

## SupersetPermissionViewMenuApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `permission` | `SupersetPermissionViewMenuApi.get_list.Permission` | yes |  |
| `view_menu` | `SupersetPermissionViewMenuApi.get_list.ViewMenu` | yes |  |

## SupersetPermissionViewMenuApi.get_list.Permission

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes |  |

## SupersetPermissionViewMenuApi.get_list.ViewMenu

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes |  |

## SupersetPermissionViewMenuApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `permission_id` | object |  |  |
| `view_menu_id` | object |  |  |

## SupersetPermissionViewMenuApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `permission_id` | object |  |  |
| `view_menu_id` | object |  |  |

## SupersetRoleApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | yes |  |

## SupersetRoleApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | yes |  |

## SupersetRoleApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes |  |

## SupersetRoleApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes |  |

## SupersetUserApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `active` | boolean |  |  |
| `changed_by` | `SupersetUserApi.get.User1` |  |  |
| `changed_on` | string (date-time) |  |  |
| `created_by` | `SupersetUserApi.get.User` |  |  |
| `created_on` | string (date-time) |  |  |
| `email` | string | yes |  |
| `fail_login_count` | integer |  |  |
| `first_name` | string | yes |  |
| `groups` | array of `SupersetUserApi.get.Group` |  |  |
| `id` | integer |  |  |
| `last_login` | string (date-time) |  |  |
| `last_name` | string | yes |  |
| `login_count` | integer |  |  |
| `roles` | array of `SupersetUserApi.get.Role` |  |  |
| `username` | string | yes |  |

## SupersetUserApi.get.Group

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  |  |
| `id` | integer |  |  |
| `label` | string |  |  |
| `name` | string | yes |  |

## SupersetUserApi.get.Role

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | yes |  |

## SupersetUserApi.get.User

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## SupersetUserApi.get.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## SupersetUserApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `active` | boolean |  |  |
| `changed_by` | `SupersetUserApi.get_list.User1` |  |  |
| `changed_on` | string (date-time) |  |  |
| `created_by` | `SupersetUserApi.get_list.User` |  |  |
| `created_on` | string (date-time) |  |  |
| `email` | string | yes |  |
| `fail_login_count` | integer |  |  |
| `first_name` | string | yes |  |
| `groups` | array of `SupersetUserApi.get_list.Group` |  |  |
| `id` | integer |  |  |
| `last_login` | string (date-time) |  |  |
| `last_name` | string | yes |  |
| `login_count` | integer |  |  |
| `roles` | array of `SupersetUserApi.get_list.Role` |  |  |
| `username` | string | yes |  |

## SupersetUserApi.get_list.Group

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  |  |
| `id` | integer |  |  |
| `label` | string |  |  |
| `name` | string | yes |  |

## SupersetUserApi.get_list.Role

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | yes |  |

## SupersetUserApi.get_list.User

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## SupersetUserApi.get_list.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## SupersetUserApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `active` | boolean |  | Is user active?It's not a good policy to remove a user, just make it inactive |
| `email` | string | yes | The user's email |
| `first_name` | string | yes | The user's first name |
| `groups` | array of integer |  | The user's roles |
| `last_name` | string | yes | The user's last name |
| `password` | string | yes | The user's password for authentication |
| `roles` | array of integer |  | The user's roles |
| `username` | string | yes | The user's username |

## SupersetUserApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `active` | boolean |  | Is user active?It's not a good policy to remove a user, just make it inactive |
| `email` | string |  | The user's email |
| `first_name` | string |  | The user's first name |
| `groups` | array of integer |  | The user's roles |
| `last_name` | string |  | The user's last name |
| `password` | string |  | The user's password for authentication |
| `roles` | array of integer |  | The user's roles |
| `username` | string |  | The user's username |

## Tab

| Field | Type | Required | Description |
|---|---|---|---|
| `children` | array of `Tab` |  |  |
| `parents` | array of string |  |  |
| `title` | string |  |  |
| `value` | string |  |  |

## TabState

| Field | Type | Required | Description |
|---|---|---|---|
| `active` | boolean |  |  |
| `autorun` | boolean |  |  |
| `database_id` | integer |  |  |
| `extra_json` | object |  |  |
| `hide_left_bar` | boolean |  |  |
| `id` | string |  |  |
| `label` | string |  |  |
| `latest_query` | `QueryResult` |  |  |
| `query_limit` | integer |  |  |
| `saved_query` | object |  |  |
| `schema` | string |  |  |
| `sql` | string |  |  |
| `table_schemas` | array of `Table` |  |  |
| `user_id` | integer |  |  |

## Table

| Field | Type | Required | Description |
|---|---|---|---|
| `database_id` | integer |  |  |
| `description` | string |  |  |
| `expanded` | boolean |  |  |
| `id` | integer |  |  |
| `schema` | string |  |  |
| `tab_state_id` | integer |  |  |
| `table` | string |  |  |

## TableExtraMetadataResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `clustering` | object |  |  |
| `metadata` | object |  |  |
| `partitions` | object |  |  |

## TableMetadataColumnsResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `duplicates_constraint` | string |  |  |
| `keys` | array of string |  |  |
| `longType` | string |  | The actual backend long type for the column |
| `name` | string |  | The column name |
| `type` | string |  | The column type |

## TableMetadataForeignKeysIndexesResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `column_names` | array of string |  |  |
| `name` | string |  | The name of the foreign key or index |
| `options` | `TableMetadataOptionsResponse` |  |  |
| `referred_columns` | array of string |  |  |
| `referred_schema` | string |  |  |
| `referred_table` | string |  |  |
| `type` | string |  |  |

## TableMetadataOptionsResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `deferrable` | boolean |  |  |
| `initially` | boolean |  |  |
| `match` | boolean |  |  |
| `ondelete` | boolean |  |  |
| `onupdate` | boolean |  |  |

## TableMetadataPrimaryKeyResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `column_names` | array of string |  |  |
| `name` | string |  | The primary key index name |
| `type` | string |  |  |

## TableMetadataResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `columns` | array of `TableMetadataColumnsResponse` |  | A list of columns and their metadata |
| `foreignKeys` | array of `TableMetadataForeignKeysIndexesResponse` |  | A list of foreign keys and their metadata |
| `indexes` | array of `TableMetadataForeignKeysIndexesResponse` |  | A list of indexes and their metadata |
| `name` | string |  | The name of the table |
| `primaryKey` | allOf(`TableMetadataPrimaryKeyResponse`) |  | Primary keys metadata |
| `selectStar` | string |  | SQL select star |

## Tables

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `schema` | string |  |  |
| `table_name` | string |  |  |

## TabsPayloadSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `all_tabs` | object |  |  |
| `tab_tree` | array of `Tab` |  |  |

## Tag

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  |
| `type` | object enum: 1, 2, 3, 4 |  |  |

## Tag1

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  |
| `type` | object enum: 1, 2, 3, 4 |  |  |

## TagGetResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  |
| `type` | string |  |  |

## TagObject

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  |  |
| `name` | string |  |  |
| `objects_to_tag` | array of |  | Objects to tag |

## TagPostBulkResponseObject

| Field | Type | Required | Description |
|---|---|---|---|
| `objects_skipped` | array of |  | Objects to tag |
| `objects_tagged` | array of |  | Objects to tag |

## TagPostBulkResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `result` | `TagPostBulkResponseObject` |  |  |

## TagPostBulkSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `tags` | array of `TagObject` |  |  |

## TagRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `changed_by` | `TagRestApi.get.User` |  |  |
| `changed_on_delta_humanized` | object |  |  |
| `created_by` | `TagRestApi.get.User1` |  |  |
| `created_on_delta_humanized` | object |  |  |
| `description` | string |  |  |
| `id` | integer |  |  |
| `name` | string |  |  |
| `type` | object enum: 1, 2, 3, 4 |  |  |

## TagRestApi.get.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `last_name` | string | yes |  |

## TagRestApi.get.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `last_name` | string | yes |  |

## TagRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `changed_by` | `TagRestApi.get_list.User` |  |  |
| `changed_on_delta_humanized` | object |  |  |
| `created_by` | `TagRestApi.get_list.User1` |  |  |
| `created_on_delta_humanized` | object |  |  |
| `description` | string |  |  |
| `id` | integer |  |  |
| `name` | string |  |  |
| `type` | object enum: 1, 2, 3, 4 |  |  |

## TagRestApi.get_list.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `last_name` | string | yes |  |

## TagRestApi.get_list.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `last_name` | string | yes |  |

## TagRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  |  |
| `name` | string |  |  |
| `objects_to_tag` | array of |  | Objects to tag |

## TagRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `description` | string |  |  |
| `name` | string |  |  |
| `objects_to_tag` | array of |  | Objects to tag |

## TaggedObjectEntityResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `changed_on` | string (date-time) |  |  |
| `created_by` | `User` |  |  |
| `creator` | string |  |  |
| `editors` | array of `SubjectResponse` |  |  |
| `id` | integer |  |  |
| `name` | string |  |  |
| `tags` | array of `TagGetResponseSchema` |  |  |
| `type` | string |  |  |
| `url` | string |  |  |

## TemporaryCachePostSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `value` | string | yes | Any type of JSON supported text. |

## TemporaryCachePutSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `value` | string | yes | Any type of JSON supported text. |

## Theme

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `json_data` | string |  |  |
| `theme_name` | string |  |  |

## ThemeRestApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `changed_by` | `ThemeRestApi.get.User` |  |  |
| `changed_on_delta_humanized` | object |  |  |
| `created_by` | `ThemeRestApi.get.User1` |  |  |
| `id` | integer |  |  |
| `is_system` | boolean |  |  |
| `is_system_dark` | boolean |  |  |
| `is_system_default` | boolean |  |  |
| `json_data` | string |  |  |
| `theme_name` | string |  |  |
| `uuid` | string (uuid) |  |  |

## ThemeRestApi.get.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## ThemeRestApi.get.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## ThemeRestApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `changed_by` | `ThemeRestApi.get_list.User` |  |  |
| `changed_by_name` | object |  |  |
| `changed_on_delta_humanized` | object |  |  |
| `created_by` | `ThemeRestApi.get_list.User1` |  |  |
| `created_on` | string (date-time) |  |  |
| `id` | integer |  |  |
| `is_system` | boolean |  |  |
| `is_system_dark` | boolean |  |  |
| `is_system_default` | boolean |  |  |
| `json_data` | string |  |  |
| `theme_name` | string |  |  |
| `uuid` | string (uuid) |  |  |

## ThemeRestApi.get_list.User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## ThemeRestApi.get_list.User1

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |

## ThemeRestApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `json_data` | string | yes |  |
| `theme_name` | string | yes |  |

## ThemeRestApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `json_data` | string | yes |  |
| `theme_name` | string | yes |  |

## UploadFileMetadata

| Field | Type | Required | Description |
|---|---|---|---|
| `items` | array of `UploadFileMetadataItem` |  |  |

## UploadFileMetadataItem

| Field | Type | Required | Description |
|---|---|---|---|
| `column_names` | array of string |  | A list of columns names in the sheet |
| `sheet_name` | string |  | The name of the sheet |

## UploadFileMetadataPostSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `delimiter` | string |  | The character used to separate values in the CSV file (e.g., a comma, semicolon, or tab). |
| `file` | string (binary) | yes | The file to upload |
| `header_row` | integer |  | Row containing the headers to use as column names(0 is first line of data). Leave empty if there is no header row. |
| `type` | object enum: csv, excel, columnar | yes | File type to upload |

## UploadPostSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `already_exists` | string enum: fail, replace, append |  | What to do if the table already exists accepts: fail, replace, append |
| `column_data_types` | string |  | [CSV only] A dictionary with column names and their data types if you need to change the defaults. Example: {'user_id':'int'}. Check Python Pandas library for supported data types |
| `column_dates` | array of string |  | [CSV and Excel only] A list of column names that should be parsed as dates. Example: date,timestamp |
| `columns_read` | array of string |  | A List of the column names that should be read |
| `dataframe_index` | boolean |  | Write dataframe index as a column. |
| `day_first` | boolean |  | [CSV only] DD/MM format dates, international and European format |
| `decimal_character` | string |  | [CSV and Excel only] Character to recognize as decimal point. Default is '.' |
| `delimiter` | string |  | [CSV only] The character used to separate values in the CSV file (e.g., a comma, semicolon, or tab). |
| `file` | string (text/csv) | yes | The file to upload |
| `header_row` | integer |  | [CSV and Excel only] Row containing the headers to use as column names (0 is first line of data). Leave empty if there is no header row. |
| `index_column` | string |  | [CSV and Excel only] Column to use as the row labels of the dataframe. Leave empty if no index column |
| `index_label` | string |  | Index label for index column. |
| `null_values` | array of string |  | [CSV and Excel only] A list of strings that should be treated as null. Examples: '' for empty strings, 'None', 'N/A', Warning: Hive database supports only a single value |
| `rows_to_read` | integer |  | [CSV and Excel only] Number of rows to read from the file. If None, reads all rows. |
| `schema` | string |  | The schema to upload the data file to. |
| `sheet_name` | string |  | [Excel only]] Strings used for sheet names (default is the first sheet). |
| `skip_blank_lines` | boolean |  | [CSV only] Skip blank lines in the CSV file. |
| `skip_initial_space` | boolean |  | [CSV only] Skip spaces after delimiter. |
| `skip_rows` | integer |  | [CSV and Excel only] Number of rows to skip at start of file. |
| `table_name` | string | yes | The name of the table to be created/appended |
| `type` | object enum: csv, excel, columnar | yes | File type to upload |

## User

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string |  |  |
| `id` | integer |  |  |
| `last_name` | string |  |  |

## User1

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string |  |  |
| `id` | integer |  |  |
| `last_name` | string |  |  |
| `username` | string |  |  |

## User2

| Field | Type | Required | Description |
|---|---|---|---|
| `attributes` | object |  |  |
| `first_name` | string |  |  |
| `last_name` | string |  |  |
| `username` | string |  |  |

## UserGroup

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string |  |  |

## UserRegistrationsRestAPI.get

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## UserRegistrationsRestAPI.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `email` | string | yes |  |
| `first_name` | string | yes |  |
| `id` | integer |  |  |
| `last_name` | string | yes |  |
| `registration_date` | string (date-time) |  |  |
| `username` | string | yes |  |

## UserRegistrationsRestAPI.post

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## UserRegistrationsRestAPI.put

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |

## UserResponseSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `email` | string |  |  |
| `first_name` | string |  |  |
| `groups` | array of `UserGroup` |  |  |
| `id` | integer |  |  |
| `is_active` | boolean |  |  |
| `is_anonymous` | boolean |  |  |
| `last_name` | string |  |  |
| `login_count` | integer |  |  |
| `username` | string |  |  |

## ValidateSQLRequest

| Field | Type | Required | Description |
|---|---|---|---|
| `catalog` | string |  |  |
| `schema` | string |  |  |
| `sql` | string | yes | SQL statement to validate |
| `template_params` | object |  |  |

## ValidateSQLResponse

| Field | Type | Required | Description |
|---|---|---|---|
| `end_column` | integer |  |  |
| `line_number` | integer |  |  |
| `message` | string |  |  |
| `start_column` | integer |  |  |

## ValidatorConfigJSON

| Field | Type | Required | Description |
|---|---|---|---|
| `op` | string enum: <, <=, >, >=, ==, != |  | The operation to compare with a threshold to apply to the SQL output |
| `threshold` | number |  |  |

## VersionChangeRecord

| Field | Type | Required | Description |
|---|---|---|---|
| `from_value` | object |  | Value at path before the save; null when the field did not exist. |
| `kind` | string |  | Semantic category of the change. First-class values in V1: 'filter', 'metric', 'dimension', 'column', 'chart', 'time_range', 'color_palette'. Falls back to 'field' for generic scalar changes that don't map to a named kind. |
| `operation` | string |  | The verb for this change: 'add', 'remove', 'move', 'edit', 'update' (a collapsed-summary record for a field whose per-leaf changes exceeded the cap), or 'announce' (a synthetic headline record). Surfaced explicitly so consumers need not infer the verb from from_value/to_value null-tests — 'move' in particular cannot be derived that way. |
| `path` | object |  | Array of segments locating the change in the entity's state. Example: ['params', 'adhoc_filters', 'country']. |
| `to_value` | object |  | Value at path after the save; null when the field was removed. |

## VersionChangedBy

| Field | Type | Required | Description |
|---|---|---|---|
| `first_name` | string |  |  |
| `id` | integer |  |  |
| `last_name` | string |  |  |

## VersionListItemSchema

| Field | Type | Required | Description |
|---|---|---|---|
| `changed_by` | allOf(`VersionChangedBy`) |  | User who produced the version, or null when the commit had no authenticated Flask user (CLI, Celery, import). |
| `changes` | array of `VersionChangeRecord` |  | Structured diff records describing the atomic field-level changes at this version, ordered by emission sequence. Empty for baseline (op=0) transactions per spec M4. |
| `issued_at` | string (date-time) |  | UTC timestamp of the commit that produced the row |
| `operation_type` | string |  | One of 'baseline', 'update', or 'delete', derived from the Continuum integer constant. Restore is not a distinct operation_type: a restore surfaces as 'update' carrying ``action_kind='restore'`` (see ACTIVITY_ACTION_KINDS). |
| `transaction_id` | integer |  | Underlying Continuum transaction id |
| `version_number` | integer |  | 0-based position in the history, oldest first |
| `version_uuid` | string (uuid) |  | Deterministic UUIDv5 derived from the entity UUID and the Continuum transaction id — stable across replicas and retention pruning. The handle accepted by the get/restore version endpoints. |

## ViewMenuApi.get

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | yes |  |

## ViewMenuApi.get_list

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | integer |  |  |
| `name` | string | yes |  |

## ViewMenuApi.post

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes |  |

## ViewMenuApi.put

| Field | Type | Required | Description |
|---|---|---|---|
| `name` | string | yes |  |

## advanced_data_type_convert_schema

| Field | Type | Required | Description |
|---|---|---|---|
| `type` | string | yes |  |
| `values` | array of object | yes |  |

## chart_get_list_schema

| Field | Type | Required | Description |
|---|---|---|---|
| `columns` | array of string |  |  |
| `filters` | array of object |  |  |
| `keys` | array of string enum: list_columns, order_columns, label_columns, description_columns, list_title, none |  |  |
| `order_column` | string |  |  |
| `order_direction` | string enum: asc, desc |  |  |
| `page` | integer |  |  |
| `page_size` | integer |  |  |
| `select_columns` | array of string |  |  |
| `viz_type_order` | array of string |  | Visualization type slugs in display-name order. Used only when order_column is viz_type. |

## database_catalogs_query_schema

| Field | Type | Required | Description |
|---|---|---|---|
| `force` | boolean |  |  |

## database_schemas_query_schema

| Field | Type | Required | Description |
|---|---|---|---|
| `catalog` | string |  |  |
| `force` | boolean |  |  |
| `upload_allowed` | boolean |  |  |

## database_tables_query_schema

| Field | Type | Required | Description |
|---|---|---|---|
| `catalog_name` | string |  |  |
| `force` | boolean |  |  |
| `schema_name` | string | yes |  |

## delete_tags_schema

Type: array of string

## get_delete_ids_schema

Type: array of integer

## get_export_ids_schema

Type: array of integer

## get_fav_star_ids_schema

Type: array of integer

## get_info_schema

| Field | Type | Required | Description |
|---|---|---|---|
| `add_columns` | object |  |  |
| `edit_columns` | object |  |  |
| `keys` | array of string enum: add_columns, edit_columns, filters, permissions, add_title, edit_title, none |  |  |

## get_item_schema

| Field | Type | Required | Description |
|---|---|---|---|
| `columns` | array of string |  |  |
| `keys` | array of string enum: show_columns, description_columns, label_columns, show_title, none |  |  |

## get_list_schema

| Field | Type | Required | Description |
|---|---|---|---|
| `columns` | array of string |  |  |
| `filters` | array of object |  |  |
| `keys` | array of string enum: list_columns, order_columns, label_columns, description_columns, list_title, none |  |  |
| `order_column` | string |  |  |
| `order_direction` | string enum: asc, desc |  |  |
| `page` | integer |  |  |
| `page_size` | integer |  |  |
| `select_columns` | array of string |  |  |

## get_recent_activity_schema

| Field | Type | Required | Description |
|---|---|---|---|
| `actions` | array of string |  |  |
| `distinct` | boolean |  |  |
| `page` | number |  |  |
| `page_size` | number |  |  |

## get_related_objects_ids_schema

Type: array of integer

## get_related_schema

| Field | Type | Required | Description |
|---|---|---|---|
| `filter` | string |  |  |
| `include_ids` | array of integer |  |  |
| `page` | integer |  |  |
| `page_size` | integer |  |  |

## get_slack_channels_schema

| Field | Type | Required | Description |
|---|---|---|---|
| `exact_match` | boolean |  |  |
| `force` | boolean |  |  |
| `page` | integer |  |  |
| `page_size` | integer |  |  |
| `search_string` | string |  |  |
| `types` | array of string enum: public_channel, private_channel |  |  |

## queries_get_updated_since_schema

| Field | Type | Required | Description |
|---|---|---|---|
| `last_updated_ms` | number | yes |  |

## screenshot_query_schema

| Field | Type | Required | Description |
|---|---|---|---|
| `force` | boolean |  |  |
| `thumb_size` | array of integer |  |  |
| `window_size` | array of integer |  |  |

## sql_lab_get_results_schema

| Field | Type | Required | Description |
|---|---|---|---|
| `key` | string | yes |  |

## thumbnail_query_schema

| Field | Type | Required | Description |
|---|---|---|---|
| `force` | boolean |  |  |

