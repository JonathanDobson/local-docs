# Twilio - Verify 1.0.0 — VerifyV2RateLimit

## GET /v2/Services/{ServiceSid}/RateLimits

operationId: `ListRateLimit`

Retrieve a list of all Rate Limits for a service.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) the resource is associated with. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/Services/{ServiceSid}/RateLimits

operationId: `CreateRateLimit`

Create a new Rate Limit for a Service

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) the resource is associated with. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `UniqueName` | string | yes | Provides a unique and addressable name to be assigned to this Rate Limit, assigned by the developer, to be optionally used in addition to SID. **This value should not contain PII.** |
| `Description` | string |  | Description of this Rate Limit |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `verify.v2.service.rate_limit` |

## GET /v2/Services/{ServiceSid}/RateLimits/{Sid}

operationId: `FetchRateLimit`

Fetch a specific Rate Limit.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) the resource is associated with. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Rate Limit resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `verify.v2.service.rate_limit` |

## POST /v2/Services/{ServiceSid}/RateLimits/{Sid}

operationId: `UpdateRateLimit`

Update a specific Rate Limit.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) the resource is associated with. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Rate Limit resource to fetch. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Description` | string |  | Description of this Rate Limit |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `verify.v2.service.rate_limit` |

## DELETE /v2/Services/{ServiceSid}/RateLimits/{Sid}

operationId: `DeleteRateLimit`

Delete a specific Rate Limit.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) the resource is associated with. |
| `Sid` | path | string | yes | The Twilio-provided string that uniquely identifies the Rate Limit resource to fetch. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
