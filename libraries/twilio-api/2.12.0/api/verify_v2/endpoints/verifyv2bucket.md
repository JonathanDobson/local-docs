# Twilio - Verify 1.0.0 — VerifyV2Bucket

## GET /v2/Services/{ServiceSid}/RateLimits/{RateLimitSid}/Buckets

operationId: `ListBucket`

Retrieve a list of all Buckets for a Rate Limit.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) the resource is associated with. |
| `RateLimitSid` | path | string | yes | The Twilio-provided string that uniquely identifies the Rate Limit resource. |
| `PageSize` | query | integer (int64) |  | How many resources to return in each list page. The default is 50, and the maximum is 1000. |
| `Page` | query | integer |  | The page index. This value is simply for client state. |
| `PageToken` | query | string |  | The page token. This is provided by the API. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | object |

## POST /v2/Services/{ServiceSid}/RateLimits/{RateLimitSid}/Buckets

operationId: `CreateBucket`

Create a new Bucket for a Rate Limit

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) the resource is associated with. |
| `RateLimitSid` | path | string | yes | The Twilio-provided string that uniquely identifies the Rate Limit resource. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Max` | integer | yes | Maximum number of requests permitted in during the interval. |
| `Interval` | integer | yes | Number of seconds that the rate limit will be enforced over. |

| Response | Description | Body |
|---|---|---|
| 201 | Created | `verify.v2.service.rate_limit.bucket` |

## GET /v2/Services/{ServiceSid}/RateLimits/{RateLimitSid}/Buckets/{Sid}

operationId: `FetchBucket`

Fetch a specific Bucket.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) the resource is associated with. |
| `RateLimitSid` | path | string | yes | The Twilio-provided string that uniquely identifies the Rate Limit resource. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Bucket. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `verify.v2.service.rate_limit.bucket` |

## POST /v2/Services/{ServiceSid}/RateLimits/{RateLimitSid}/Buckets/{Sid}

operationId: `UpdateBucket`

Update a specific Bucket.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) the resource is associated with. |
| `RateLimitSid` | path | string | yes | The Twilio-provided string that uniquely identifies the Rate Limit resource. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Bucket. |

Request body (application/x-www-form-urlencoded): object

| Field | Type | Required | Description |
|---|---|---|---|
| `Max` | integer |  | Maximum number of requests permitted in during the interval. |
| `Interval` | integer |  | Number of seconds that the rate limit will be enforced over. |

| Response | Description | Body |
|---|---|---|
| 200 | OK | `verify.v2.service.rate_limit.bucket` |

## DELETE /v2/Services/{ServiceSid}/RateLimits/{RateLimitSid}/Buckets/{Sid}

operationId: `DeleteBucket`

Delete a specific Bucket.

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `ServiceSid` | path | string | yes | The SID of the [Service](https://www.twilio.com/docs/verify/api/service) the resource is associated with. |
| `RateLimitSid` | path | string | yes | The Twilio-provided string that uniquely identifies the Rate Limit resource. |
| `Sid` | path | string | yes | A 34 character string that uniquely identifies this Bucket. |

| Response | Description | Body |
|---|---|---|
| 204 | The resource was deleted successfully. |  |
