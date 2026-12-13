# Twilio - Supersim 1.0.0 — SupersimV1UsageRecord

## GET /v1/UsageRecords

operationId: `ListUsageRecord`

List UsageRecords

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sim` | query | string |  | SID or unique name of a Sim resource. Only show UsageRecords representing usage incurred by this Super SIM. |
| `Fleet` | query | string |  | SID or unique name of a Fleet resource. Only show UsageRecords representing usage for Super SIMs belonging to this Fleet resource at the time the usage occurred. |
| `Network` | query | string |  | SID of a Network resource. Only show UsageRecords representing usage on this network. |
| `IsoCountry` | query | string (iso-country-code) |  | Alpha-2 ISO Country Code. Only show UsageRecords representing usage in this country. |
| `Group` | query | `usage_record_enum_group` |  | Dimension over which to aggregate usage records. Can be: `sim`, `fleet`, `network`, `isoCountry`. Default is to not aggregate across any of these dimensions, UsageRecords will be aggregated into the time buckets described by the `Granularity` parameter. |
| `Granularity` | query | `usage_record_enum_granularity` |  | Time-based grouping that UsageRecords should be aggregated by. Can be: `hour`, `day`, or `all`. Default is `all`. `all` returns one UsageRecord that describes the usage for the entire period. |
| `StartTime` | query | string (date-time) |  | Only include usage that occurred at or after this time, specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. Default is one month before the `end_time`. |
| `EndTime` | query | string (date-time) |  | Only include usage that occurred before this time (exclusive), specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. Default is the current time. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
