# Twilio - Serverless 1.0.0 — ServerlessV1Log

## GET /v1/Services/{ServiceSid}/Environments/{EnvironmentSid}/Logs

operationId: `ListLog`

Retrieve a list of all logs.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to read the Log resource from. |
| `EnvironmentSid` | path | string | yes | The SID of the environment with the Log resources to read. |
| `FunctionSid` | query | string |  | The SID of the function whose invocation produced the Log resources to read. |
| `StartDate` | query | string (date-time) |  | The date/time (in GMT, ISO 8601) after which the Log resources must have been created. Defaults to 1 day prior to current date/time. |
| `EndDate` | query | string (date-time) |  | The date/time (in GMT, ISO 8601) before which the Log resources must have been created. Defaults to current date/time. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## GET /v1/Services/{ServiceSid}/Environments/{EnvironmentSid}/Logs/{Sid}

operationId: `FetchLog`

Retrieve a specific log.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the Service to fetch the Log resource from. |
| `EnvironmentSid` | path | string | yes | The SID of the environment with the Log resource to fetch. |
| `Sid` | path | string | yes | The SID of the Log resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `serverless.v1.service.environment.log` |
