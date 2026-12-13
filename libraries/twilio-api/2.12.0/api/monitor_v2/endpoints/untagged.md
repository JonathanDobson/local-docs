# Twilio - Alarms 1.0.0 — untagged

## GET /v2/Alarms

operationId: `ListAlarms`

Fetch list of Alarms

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `PageSize` | query | integer |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |
| `SortOrder` | query | string enum: asc, desc |  |  |

| Response | Description | Body |
|---|---|---|
| 200 | List of Alarms | object |
| 400 | BAD REQUEST (`BadRequest`) | `TwilioServiceErrorResponse` |
| 401 | UNAUTHORIZED (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 500 | INTERNAL SERVER ERROR (`InternalServerError`) | `TwilioServiceErrorResponse` |

## POST /v2/Alarms

operationId: `CreateAlarm`

Create an alarm

Request body (application/json): `monitor.v2.alarm_create_object`

| Response | Description | Body |
|---|---|---|
| 201 | Created | `monitor.v2.alarm.sid_repsonse` |
| 400 | BAD REQUEST (`BadRequest`) | `TwilioServiceErrorResponse` |
| 401 | UNAUTHORIZED (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 429 | TOO MANY REQUEST (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 409 | CONFLICT (`Conflict`) | `TwilioServiceErrorResponse` |
| 500 | INTERNAL SERVER ERROR (`InternalServerError`) | `TwilioServiceErrorResponse` |

## GET /v2/Alarms/{Sid}

operationId: `FetchAlarm`

Get alarm

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | Sid |

| Response | Description | Body |
|---|---|---|
| 200 | Ok | `monitor.v2.alarm_body` |
| 400 | BAD REQUEST (`BadRequest`) | `TwilioServiceErrorResponse` |
| 401 | UNAUTHORIZED (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 404 | NOT FOUND (`NotFound`) | `TwilioServiceErrorResponse` |
| 429 | TOO MANY REQUEST (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 500 | INTERNAL SERVER ERROR (`InternalServerError`) | `TwilioServiceErrorResponse` |

## PUT /v2/Alarms/{Sid}

operationId: `UpdateAlarm`

Update alarm

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | Sid |

Request body (application/json): `monitor.v2.alarm_create_object`

| Response | Description | Body |
|---|---|---|
| 200 | Ok | `monitor.v2.alarm.sid_repsonse` |
| 400 | BAD REQUEST (`BadRequest`) | `TwilioServiceErrorResponse` |
| 401 | UNAUTHORIZED (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 404 | NOT FOUND (`NotFound`) | `TwilioServiceErrorResponse` |
| 429 | TOO MANY REQUEST (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 500 | INTERNAL SERVER ERROR (`InternalServerError`) | `TwilioServiceErrorResponse` |

## DELETE /v2/Alarms/{Sid}

operationId: `DeleteAlarm`

Delete alarm

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | Sid |

| Response | Description | Body |
|---|---|---|
| 204 | NO CONTENT (`NoContent`) |  |
| 400 | BAD REQUEST (`BadRequest`) | `TwilioServiceErrorResponse` |
| 401 | UNAUTHORIZED (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 404 | NOT FOUND (`NotFound`) | `TwilioServiceErrorResponse` |
| 429 | TOO MANY REQUEST (`TooManyRequests`) | `TwilioServiceErrorResponse` |
| 500 | INTERNAL SERVER ERROR (`InternalServerError`) | `TwilioServiceErrorResponse` |

## PUT /v2/Alarms/{Sid}/status

operationId: `UpdateAlarmStatus`

Update status of alarm between enabled and disabled

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `Sid` | path | string | yes | Sid |

Request body (application/json): `monitor.v2.alarm_status`

| Response | Description | Body |
|---|---|---|
| 204 | NO CONTENT (`NoContent`) |  |
| 400 | BAD REQUEST (`BadRequest`) | `TwilioServiceErrorResponse` |
| 401 | UNAUTHORIZED (`Unauthorized`) | `TwilioServiceErrorResponse` |
| 404 | NOT FOUND (`NotFound`) | `TwilioServiceErrorResponse` |
| 500 | INTERNAL SERVER ERROR (`InternalServerError`) | `TwilioServiceErrorResponse` |
