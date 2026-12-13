# Twilio - Alarms 1.0.0 — schemas

## TwilioServiceErrorResponse

Twilio error response

| Field | Type | Required | Description |
|---|---|---|---|
| `message` | string |  | Error message |
| `code` | integer (int32) |  | Twilio error code |
| `user_error` | boolean |  | Indicates if it was a user error |
| `http_status_code` | integer |  | Http error code returned |
| `params` | object |  |  |
| `more_info` | string |  | More information link |
| `status` | integer (int32) |  | HTTP status code |

## alarm

Basic user friendly view representation of an alarm.

| Field | Type | Required | Description |
|---|---|---|---|
| `friendlyName` | `friendly_name` |  |  |
| `description` | string |  | Description for the alarm. |
| `datasetName` | string | yes | Dataset for the alarm. |
| `alertConfigSid` | string | yes | Sid for the alarm. |
| `enabled` | boolean | yes | Is alarm enbled? Default is true. |
| `dateUpdatedEpochMilli` | integer (int64) | yes | Date Updated epoch for the alarm. |
| `product` | string | yes | Product the alarm is related to |

## friendly_name

Friendly name for alarm

Type: string

## monitor.v2.alarm.sid_repsonse

Alarm sid

| Field | Type | Required | Description |
|---|---|---|---|
| `sid` | string |  |  |

## monitor.v2.alarm_body

Alarm response body

| Field | Type | Required | Description |
|---|---|---|---|
| `friendlyName` | `friendly_name` | yes |  |
| `queryType` | `query_type` | yes |  |
| `query` | string |  | Value to query for |
| `triggerValue` | integer | yes | Threshold to send customer alarm notification |
| `timeWindow` | `time_window` | yes |  |
| `email` | array of string (email) |  | Email notifications to send |
| `webhook` | string (uri) |  | Webhook notification to send |
| `consoleIndicator` | boolean |  | Whether to send console notifications |
| `description` | string | yes | Description for the alarm. |
| `enabled` | boolean | yes | Is alarm enbled? Default is true. |
| `product` | string | yes | Product the alarm is related to. |
| `alertConfigSid` | string | yes | Sid for the alarm |
| `dateUpdated` | string (date-time) | yes | The date and time in UTC when the alarm was last updated specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format |
| `dateCreated` | string (date-time) | yes | The date and time in UTC when the alarm was created specified in [ISO 8601](https://en.wikipedia.org/wiki/ISO_8601) format. |

## monitor.v2.alarm_create_object

Alarm object

| Field | Type | Required | Description |
|---|---|---|---|
| `friendlyName` | `friendly_name` | yes |  |
| `queryType` | `query_type` | yes |  |
| `query` | string |  | Value to query for |
| `triggerValue` | integer | yes | Threshold to send customer alarm notification |
| `timeWindow` | `time_window` | yes |  |
| `email` | array of string |  | Email notifications to send |
| `webhook` | string |  | Webhook notification to send |
| `consoleIndicator` | boolean |  | Whether to send console notifications |
| `description` | string | yes | Description for the alarm. |
| `enabled` | boolean | yes | Is alarm enbled? Default is true. |

## monitor.v2.alarm_status

Enable or disable alarm

| Field | Type | Required | Description |
|---|---|---|---|
| `enabled` | boolean | yes | status of alarm |

## query_type

Type of query

Type: string enum: ERROR_CODE, LOG_LEVEL, ALL

## time_window

Time window for alarm to trigger

Type: string enum: FIVE_MINS, FIFTEEN_MINS, ONE_HOUR, TWELVE_HOURS, ONE_DAY

