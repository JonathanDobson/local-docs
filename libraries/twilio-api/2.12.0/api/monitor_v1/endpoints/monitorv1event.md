# Twilio - Monitor 1.0.0 — MonitorV1Event

## GET /v1/Events/{Sid}

operationId: `FetchEvent`

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | The SID of the Event resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `monitor.v1.event` |

## GET /v1/Events

operationId: `ListEvent`

Returns a list of events in the account, sorted by event-date.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ActorSid` | query | string |  | Only include events initiated by this Actor. Useful for auditing actions taken by specific users or API credentials. |
| `EventType` | query | string |  | Only include events of this [Event Type](https://www.twilio.com/docs/usage/monitor-events#event-types). |
| `ResourceSid` | query | string |  | Only include events that refer to this resource. Useful for discovering the history of a specific resource. |
| `SourceIpAddress` | query | string |  | Only include events that originated from this IP address. Useful for tracking suspicious activity originating from the API or the Twilio Console. |
| `StartDate` | query | string (date-time) |  | Only include events that occurred on or after this date. Specify the date in GMT and [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `EndDate` | query | string (date-time) |  | Only include events that occurred on or before this date. Specify the date in GMT and [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |
