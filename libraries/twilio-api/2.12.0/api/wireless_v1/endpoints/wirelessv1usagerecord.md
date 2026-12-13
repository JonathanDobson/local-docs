# Twilio - Wireless 1.0.0 — WirelessV1UsageRecord

## GET /v1/UsageRecords

operationId: `ListAccountUsageRecord`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `End` | query | string (date-time) |  | Only include usage that has occurred on or before this date. Format is [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html). |
| `Start` | query | string (date-time) |  | Only include usage that has occurred on or after this date. Format is [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html). |
| `Granularity` | query | `account_usage_record_enum_granularity` |  | How to summarize the usage by time. Can be: `daily`, `hourly`, or `all`. A value of `all` returns one Usage Record that describes the usage for the entire period. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/Sims/{SimSid}/UsageRecords

operationId: `ListUsageRecord`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `SimSid` | path | string | yes | The SID of the [Sim resource](https://www.twilio.com/docs/iot/wireless/api/sim-resource) to read the usage from. |
| `End` | query | string (date-time) |  | Only include usage that occurred on or before this date, specified in [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html). The default is the current time. |
| `Start` | query | string (date-time) |  | Only include usage that has occurred on or after this date, specified in [ISO 8601](https://www.iso.org/iso-8601-date-and-time-format.html). The default is one month before the `end` parameter value. |
| `Granularity` | query | `usage_record_enum_granularity` |  | How to summarize the usage by time. Can be: `daily`, `hourly`, or `all`. The default is `all`. A value of `all` returns one Usage Record that describes the usage for the entire period. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
