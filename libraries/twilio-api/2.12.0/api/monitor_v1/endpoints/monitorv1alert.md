# Twilio - Monitor 1.0.0 — MonitorV1Alert

## GET /v1/Alerts/{Sid}

operationId: `FetchAlert`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Alert resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `monitor.v1.alert-instance` |

## GET /v1/Alerts

operationId: `ListAlert`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `LogLevel` | query | string |  | Only show alerts for this log-level. Can be: `error`, `warning`, `notice`, or `debug`. |
| `StartDate` | query | string (date-time) |  | Only include alerts that occurred on or after this date and time. Specify the date and time in GMT and format as `YYYY-MM-DD` or `YYYY-MM-DDThh:mm:ssZ`. Queries for alerts older than 30 days are not supported. |
| `EndDate` | query | string (date-time) |  | Only include alerts that occurred on or before this date and time. Specify the date and time in GMT and format as `YYYY-MM-DD` or `YYYY-MM-DDThh:mm:ssZ`. Queries for alerts older than 30 days are not supported. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
